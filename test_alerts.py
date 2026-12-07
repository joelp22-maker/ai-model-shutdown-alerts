#!/usr/bin/env python3
"""Self-test for alerts.py. No network, no GitHub: `python3 test_alerts.py`."""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alerts as A  # noqa: E402

TODAY = "2026-12-07"


def reg_of(extra=None, n=220):
    """A registry big enough to be believed: n filler models, all long gone."""
    models = {}
    for i in range(n):
        models["old-%d" % i] = {"id": "old-%d" % i, "records": [{
            "id": "old-%d" % i, "provider": "Filler", "shutdown": "2024-01-04", "state": "gone",
            "source": "https://example.com/f", "quote": "gone"}]}
    models.update(extra or {})
    return {"models": models}


def rec(id_, provider, date, state="on_notice", **kw):
    r = {"id": id_, "provider": provider, "shutdown": date, "state": state,
         "source": "https://example.com/" + provider.lower(), "quote": "The model retires. Ask @octocat about #12."}
    r.update(kw)
    return r


class FakeGh:
    def __init__(self, issues=None, releases=None):
        self.issues = dict(issues or {})
        self.releases = list(releases or [])
        self.calls = []
        self.bodies = []

    def __call__(self, args, text=None):
        self.calls.append(args[:3])
        self.bodies.append(text or "")
        if args[:2] == ["issue", "list"]:
            return json.dumps([{"title": t, "number": n} for t, n in self.issues.items()])
        if args[:2] == ["issue", "create"]:
            n = 100 + len(self.issues)
            self.issues[args[args.index("--title") + 1]] = n
            return "https://github.com/x/y/issues/%d\n" % n
        if args[:2] == ["release", "list"]:
            return json.dumps([{"tagName": t} for t in self.releases])
        if args[:2] == ["release", "create"]:
            if args[2] in self.releases:
                raise RuntimeError("exists")
            self.releases.append(args[2])
        return ""

    def did(self, a, b):
        return [c for c in self.calls if c[:2] == [a, b]]


def quiet(*a, **k):
    pass


def run(reg, state, today=TODAY, gh=None, **kw):
    return A.run_once(reg, copy.deepcopy(state), today, apply=gh is not None, run=gh or quiet, repo="x/y",
                      say=quiet, **kw)


def main():
    checks = 0

    def ok(cond, what):
        nonlocal checks
        checks += 1
        if not cond:
            raise SystemExit("FAILED: " + what)

    base = reg_of({
        "alpha": {"id": "alpha", "records": [rec("alpha", "OpenAI", "2027-03-01")]},
        "beta": {"id": "beta", "records": [rec("beta", "Anthropic", "")]},
        "soon": {"id": "soon", "records": [rec("soon", "OpenAI", "2026-12-20")]},
    })

    # 1. A first run tells nobody about a date: it opens the issues and cuts the first list.
    gh = FakeGh()
    s0, files, rep = run(base, None, gh=gh)
    ok(rep["first"] and rep["events"] == 0 and rep["comments"] == 0, "a first run must not announce anything")
    ok(len(gh.did("issue", "create")) == 1 and len(gh.did("issue", "lock")) == 1,
       "one locked issue for the one provider with a date ahead")
    ok(len(gh.did("release", "create")) == 1 and "first list" in rep["release"], "the first release is the first list")
    ok(s0["last_release"] == TODAY and s0["pending"] == [], "the release is remembered")
    ok(A.START in files[A.README] and "issue #100" in files[A.README], "the README table names the issue")
    ok(json.loads(files[A.SNAPSHOT])["shutdowns"][0]["id"] == "soon", "the snapshot is soonest first")

    # 2. The same registry an hour later: nothing at all.
    gh = FakeGh(issues=gh.issues, releases=gh.releases)
    s1, _, rep = run(base, s0, gh=gh)
    ok(rep["events"] == 0 and not gh.did("issue", "comment") and not gh.did("release", "create"),
       "an unchanged registry must be silent")
    ok(s1["vals"] == s0["vals"] and sorted(s1["told"]) == sorted(s0["told"]), "and keep the same state")

    # 3. We re-read a page (checked moves): still nothing.
    again = copy.deepcopy(base)
    again["models"]["alpha"]["records"][0]["checked"] = "2026-12-08"
    ok(run(again, s0)[2]["events"] == 0, "the day we re-read a page is not news")

    # 4. Published, moved, withdrawn.
    moved = copy.deepcopy(base)
    moved["models"]["alpha"]["records"][0]["shutdown"] = "2027-06-01"
    moved["models"]["beta"]["records"][0]["shutdown"] = "2027-02-02"
    moved["models"]["soon"]["records"][0]["shutdown"] = ""
    gh = FakeGh(issues=gh.issues, releases=gh.releases)
    s2, _, rep = run(moved, s0, gh=gh)
    kinds = sorted(e["type"] for e in s2["pending"])
    ok(kinds == ["moved", "new", "withdrawn"], "published, moved and withdrawn are each told once: %r" % kinds)
    ok(len(gh.did("issue", "comment")) == 2 and len(gh.did("issue", "create")) == 1,
       "one comment per provider; Anthropic's issue is opened when it first has a date")
    text = "\n".join(gh.bodies)
    ok("moved from 1 Mar 2027 to **1 Jun 2027**" in text and "no longer on the provider's page" in text,
       "the words say what happened")
    ok("@octocat" not in text and "&#64;octocat" in text and "#12" not in text.replace("&#35;12", ""),
       "a quoted passage can never ping a GitHub user or link an issue")
    ok("Sent by software" in text, "every notice says it is automated")
    ok(not gh.did("release", "create"), "no second release inside the week")
    ok(run(moved, s2)[2]["events"] == 0, "and told once only")

    # 5. A week on, the release carries the week's changes and empties the queue.
    gh = FakeGh(issues=gh.issues, releases=gh.releases)
    s3, _, rep = run(moved, s2, today="2026-12-14", gh=gh)
    ok(len(gh.did("release", "create")) == 1 and "1 new date, 1 moved, 1 withdrawn" in rep["release"],
       "the weekly release counts the week: %r" % rep["release"])
    ok(s3["pending"] == [] and s3["last_release"] == "2026-12-14", "the queue is emptied")

    # 6. Our own re-key (same model, same date, new label) is silent.
    rekey = copy.deepcopy(base)
    rekey["models"]["alpha"]["records"] = [rec("alpha", "OpenAI", "2027-03-01", platform="OpenAI API")]
    ok(run(rekey, s0)[2]["events"] == 0, "a record we re-labelled is not a provider's announcement")

    near = copy.deepcopy(base)
    near["models"]["soon"]["records"] = [rec("soon", "OpenAI", "2026-12-20", platform="OpenAI API")]
    ok(run(near, s0)[2]["events"] == 0, "and a re-labelled record inside 30 days gets no reminder for it")

    # 6b. So is one we moved under another model key, even a run later, when
    # the provider and the id it prints are the same.
    other = copy.deepcopy(base)
    other["models"]["openai-alpha"] = {"id": "openai-alpha", "records": [rec("Alpha", "OpenAI", "2027-03-01")]}
    del other["models"]["alpha"]
    ok(run(other, s0)[2]["events"] == 0, "a record moved to another model key is not news")
    gone_first = copy.deepcopy(base)
    del gone_first["models"]["alpha"]
    ok(run(other, run(gone_first, s0)[0])[2]["events"] == 0, "nor when the move takes two runs")
    stranger = copy.deepcopy(gone_first)
    stranger["models"]["gamma"] = {"id": "gamma", "records": [rec("gamma", "Mistral AI", "2027-03-01")]}
    ok(run(stranger, s0)[2]["events"] == 1, "but another provider's model with the same date is news")

    # 7. A record that leaves and comes back unchanged is silent both times; changed, it is a move.
    left = copy.deepcopy(base)
    del left["models"]["alpha"]
    s4, _, rep = run(left, s0)
    ok(rep["events"] == 0 and len(s4["ghosts"]) == 1, "a record leaving our registry is not news")
    ok(run(base, s4)[2]["events"] == 0, "nor is it coming back the same")
    back = copy.deepcopy(base)
    back["models"]["alpha"]["records"][0]["shutdown"] = "2027-09-09"
    s5 = run(back, s4)[0]
    ok([e["type"] for e in s5["pending"]] == ["moved"] and s5["pending"][0]["was"] == "2027-03-01",
       "coming back with another date is a move")

    # 8. 30, 7 and 1 day(s) before: once each, never on the day a date was itself the news.
    told = []
    s = s0
    for day in ("2026-12-12", "2026-12-13", "2026-12-14", "2026-12-18", "2026-12-19", "2026-12-20"):
        gh = FakeGh(issues={A.issue_title("OpenAI"): 100}, releases=[day])
        s, _, rep = run(base, s, today=day, gh=gh)
        told.append(len(gh.did("issue", "comment")))
    ok(told == [0, 1, 0, 0, 1, 0], "one reminder at 7 days and one at 1 day: %r" % told)
    ok(run(base, s, today="2026-12-21")[2]["events"] == 0, "nothing once the date has passed")

    # 9. Far too many changes at once is our reading breaking: nothing told, nothing kept.
    many = {"m%d" % i: {"id": "m%d" % i, "records": [rec("m%d" % i, "Azure", "2027-05-05")]} for i in range(80)}
    big0 = run(reg_of(many), None)[0]
    wiped = copy.deepcopy(reg_of(many))
    for m in many:
        wiped["models"][m]["records"][0]["shutdown"] = ""
    try:
        run(wiped, big0)
        ok(False, "eighty withdrawals in one run must be held")
    except SystemExit as e:
        ok("nothing was told" in str(e), "held, with the reason")
    ok(len(run(wiped, big0, force=True)[0]["pending"]) == 80, "and can be let through by a person")
    try:
        run({"models": {"a": {"records": [rec("a", "X", "2027-01-01")]}}}, s0)
        ok(False, "a registry of one record must be refused")
    except SystemExit:
        ok(True, "")

    # 10. State lost (the folder was pushed afresh): no announcement, no second release that week.
    gh = FakeGh(issues={A.issue_title("OpenAI"): 100}, releases=["2026-12-05"])
    s6, _, rep = run(base, None, gh=gh)
    ok(rep["events"] == 0 and not gh.did("release", "create") and not gh.did("issue", "create")
       and s6["last_release"] == "2026-12-05", "a lost state starts again quietly from GitHub's own record")

    # 11. The README: the section is replaced, the rest is kept.
    out = A.put_section("top\n" + A.START + "\nold\n" + A.END + "\nbottom\n", A.START + "\nnew\n" + A.END)
    ok(out == "top\n" + A.START + "\nnew\n" + A.END + "\nbottom\n", "only the marked section changes")

    print("ok: %d checks" % checks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
