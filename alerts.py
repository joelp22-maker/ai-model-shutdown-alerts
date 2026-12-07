#!/usr/bin/env python3
"""Tell the people watching this repository when an AI model's shutdown date
is published, moved or withdrawn. Standard library only.

    python3 alerts.py                 # read the registry, print what would be told, change nothing on GitHub
    python3 alerts.py --apply         # the scheduled job: also open/comment the provider issues and cut the weekly release
    python3 alerts.py --registry F    # read the registry from a file instead of the site

What it reads:  https://referencesource.org/models/index.json  (every record is
                one provider's own published statement about one model on one
                platform, with the passage quoted and the page it is on)
What it writes: data/shutdowns.json  the dated shutdowns still ahead, soonest first
                data/state.json      what has been told, so nothing is told twice
                README.md            the table between the two "upcoming" markers
On GitHub (--apply only):
                one locked issue per provider, commented the day something changes
                and 30, 7 and 1 day(s) before each date;
                one release a week listing the week's changes and the next 30 days.

Three contracts, copied from the sender on the site:
  1. Nothing is told because WE re-read a page. Only a date that is new,
     different or gone is news.
  2. A record we re-labelled ourselves is not a provider's announcement: a
     newcomer whose model just lost a record with the same date is adopted
     without a word, and so is a record that left and came back unchanged.
  3. If far more changes at once than any week has ever held, that is our
     reading that broke, not thirty providers acting together: nothing is told,
     nothing is kept, and the job fails so somebody looks.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request

SITE = "https://referencesource.org"
REGISTRY = SITE + "/models/index.json"
# Named so the site leaves this job out of its count of readers.
UA = "referencesource-selfcheck/1.0 (ai-model-shutdown-alerts; this repository's own scheduled job)"
HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "data", "state.json")
SNAPSHOT = os.path.join(HERE, "data", "shutdowns.json")
README = os.path.join(HERE, "README.md")
BUCKETS = (30, 7, 1)
RELEASE_EVERY_DAYS = 7
HOLD_ABOVE = 60          # change events in one run; see contract 3
GHOST_DAYS = 30
MAX_LINES = 40           # per comment
SEP, MARK = "\u0001", "\u0002"
START, END = "<!-- upcoming:start -->", "<!-- upcoming:end -->"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


# ------------------------------------------------------------ the registry

def fetch(url=REGISTRY):
    req = urllib.request.Request(url, headers={"user-agent": UA, "accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def flatten(reg, today):
    """One row per (model, provider, platform, version) record."""
    rows = {}
    for mkey in sorted(reg.get("models") or {}):
        for rec in (reg["models"][mkey].get("records") or []):
            key = SEP.join(str(x or "") for x in (
                mkey, rec.get("id"), rec.get("provider"), rec.get("platform"), rec.get("version")))
            date = rec.get("shutdown") or ""
            if date and not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
                date = ""
            gone = rec.get("state") == "gone" or bool(date and date < today)
            rows[key] = {
                "model": mkey, "id": str(rec.get("id") or mkey),
                "provider": str(rec.get("provider") or "Unknown provider"),
                "platform": str(rec.get("platform") or ""), "version": str(rec.get("version") or ""),
                "shutdown": date, "gone": gone,
                "days_left": days_between(date, today) if date else None,
                "replacement": str(rec.get("replacement") or ""),
                "source": str(rec.get("source") or ""), "quote": str(rec.get("quote") or ""),
                "checked": str(rec.get("checked") or ""),
                "page": SITE + "/models/" + mkey + "/",
            }
    return rows


def days_between(date, today):
    return (datetime.date.fromisoformat(date) - datetime.date.fromisoformat(today)).days


# ------------------------------------------------------------ what is news

def baseline(rows, today):
    """What a first run holds as already told. Sends nothing."""
    vals, told = {}, []
    for k, r in rows.items():
        vals[k] = r["shutdown"]
        if r["shutdown"] and not r["gone"]:
            told += [MARK.join((k, r["shutdown"], str(b))) for b in BUCKETS if r["days_left"] <= b]
    return {"vals": vals, "told": told, "ghosts": {}, "pending": [], "last_release": "", "issues": {}}


def diff(state, rows, today):
    """-> (events, new_vals, new_told, new_ghosts). Pure."""
    old = state.get("vals") or {}
    had = set(state.get("told") or [])
    # Records we held and no longer do, with the date each carried and the day
    # it left. One that left this very run is among them.
    ghosts = dict(state.get("ghosts") or {})
    for k, date in old.items():
        if k not in rows:
            ghosts[k] = [date, today]

    def kin(a, b):
        """The same record under another label of ours: the same model, or the
        same provider printing the same id."""
        pa, pb = a.split(SEP), b.split(SEP)
        return pa[0] == pb[0] or (pa[2] == pb[2] and pa[1].lower() == pb[1].lower())

    vals, told, events = {}, [], []
    for k, r in rows.items():
        date = r["shutdown"]
        vals[k] = date
        said = False
        if k not in old:
            ghost = ghosts.pop(k, None)
            if ghost is not None:
                # It left and came back. Unchanged: silent. Changed: a move.
                if ghost[0] != date and date and not r["gone"]:
                    events.append(event("moved" if ghost[0] else "new", r, ghost[0]))
                said = True                            # either way, no reminder on top
            else:
                twin = next((g for g in ghosts if ghosts[g][0] == date and kin(g, k)), None)
                if twin is not None:
                    del ghosts[twin]                   # ours, re-keyed: silent,
                    said = True                        # and its reminders count as sent
                elif date and not r["gone"]:
                    events.append(event("new", r))
                    said = True
        elif old[k] != date:
            if date and not r["gone"]:
                events.append(event("moved" if old[k] else "new", r, old[k]))
                said = True
            elif not date and old[k] >= today:
                events.append(event("withdrawn", r, old[k]))
                said = True
        if date and not r["gone"]:
            bs = [b for b in BUCKETS if r["days_left"] <= b]
            fresh = [b for b in bs if MARK.join((k, date, str(b))) not in had]
            told += [MARK.join((k, date, str(b))) for b in bs]
            if fresh and not said:
                events.append(event("due", r, bucket=min(fresh)))
    cut = (datetime.date.fromisoformat(today) - datetime.timedelta(days=GHOST_DAYS)).isoformat()
    ghosts = {k: v for k, v in ghosts.items() if v[1] >= cut and k not in rows}
    return events, vals, told, ghosts


def event(kind, r, was="", bucket=None):
    e = {"type": kind, "was": was or ""}
    if bucket is not None:
        e["bucket"] = bucket
    for f in ("model", "id", "provider", "platform", "version", "shutdown", "days_left",
              "replacement", "source", "quote", "page"):
        e[f] = r[f]
    return e


# ------------------------------------------------------------ the words

def code(s):
    return "`" + str(s).replace("`", "'") + "`"


def quiet(s):
    """A provider's passage, made unable to ping a GitHub user or link an issue."""
    s = re.sub(r"[\s|*]+", " ", str(s)).strip()
    s = s.replace("&", "&amp;").replace("#", "&#35;").replace("@", "&#64;").replace("<", "&lt;").replace(">", "&gt;")
    return s[:320] + ("…" if len(s) > 320 else "")


def nice(date):
    d = datetime.date.fromisoformat(date)
    return "{} {} {}".format(d.day, MONTHS[d.month - 1], d.year)


def in_days(n):
    return "today" if n == 0 else "tomorrow" if n == 1 else "in {} days".format(n)


def where(e):
    """Provider and platform, said once when one only repeats the other."""
    words = lambda s: set(re.findall(r"[a-z0-9]+", s.lower()))
    out, plat = e["provider"], e["platform"]
    if plat and plat.lower().startswith(out.lower()):
        out = plat
    elif plat and not words(plat) <= words(out):
        out += ", " + plat
    if e["version"]:
        out += ", version " + e["version"]
    return out


def line(e, with_quote=True):
    head = "- {} on {}: ".format(code(e["id"]), where(e))
    if e["type"] == "new":
        body = "the provider's page now carries a shutdown date: **{}** ({}).".format(
            nice(e["shutdown"]), in_days(e["days_left"]))
    elif e["type"] == "moved":
        body = "the shutdown date moved from {} to **{}** ({}).".format(
            nice(e["was"]), nice(e["shutdown"]), in_days(e["days_left"]))
    elif e["type"] == "withdrawn":
        body = ("the shutdown date {} is no longer on the provider's page as we read it. "
                "That is not a promise the model stays.").format(nice(e["was"]))
    else:
        body = "shuts down **{}**, on {}.".format(in_days(e["days_left"]), nice(e["shutdown"]))
    if e["replacement"] and e["type"] != "withdrawn":
        body += " Replacement the provider names: {}.".format(code(e["replacement"]))
    tail = " [our record]({})".format(e["page"])
    if e["source"]:
        tail += " · [the provider's page]({})".format(e["source"])
    out = head + body + tail
    if with_quote and e["quote"] and e["type"] != "due":
        out += "\n  > " + quiet(e["quote"])
    return out


FOOT = ("\n\n---\nSent by software, from [referencesource.org/models]({}/models/). The dates and the quoted "
        "passages are the providers' own, as of the day we last read each page; a provider can move a date "
        "before we read it again. To stop: press **Unsubscribe** on this issue, or change **Watch** on the "
        "repository.").format(SITE)


def comment_text(events):
    order = {"withdrawn": 0, "moved": 1, "new": 2, "due": 3}
    events = sorted(events, key=lambda e: (order[e["type"]], e["shutdown"] or e["was"], e["id"]))
    lines = [line(e) for e in events[:MAX_LINES]]
    if len(events) > MAX_LINES:
        lines.append("- and {} more: see the table in the README.".format(len(events) - MAX_LINES))
    return "\n".join(lines) + FOOT


def issue_title(provider):
    return provider + ": AI model shutdown dates (subscribe to be told)"


def issue_body(provider, rows):
    ahead = upcoming(rows, provider=provider)
    out = ["Press **Subscribe** on the right and GitHub tells you, by email or in your notifications, "
           "the day **{}** publishes, moves or withdraws a model's shutdown date, and again 30, 7 and 1 "
           "day(s) before each date. Nothing else is posted here, and the issue is locked so nobody else "
           "can post to you either.".format(provider), "",
           "Every notice names the model, the date, the provider's own page and the passage on it that "
           "says so. It is posted by software.", ""]
    if ahead:
        out.append("**Ahead when this issue was opened ({}):**".format(len(ahead)))
        out += ["- {}: {} on {}".format(nice(r["shutdown"]), code(r["id"]), where(r)) for r in ahead[:60]]
        if len(ahead) > 60:
            out.append("- and {} more in the README.".format(len(ahead) - 60))
    out += ["", "For only the models your own code calls, in Slack, Discord, Google Chat or on your phone: "
            + SITE + "/models/watch/"]
    return "\n".join(out)


def upcoming(rows, within=None, provider=None):
    out = [r for r in rows.values() if r["shutdown"] and not r["gone"]
           and (within is None or r["days_left"] <= within)
           and (provider is None or r["provider"] == provider)]
    return sorted(out, key=lambda r: (r["shutdown"], r["provider"], r["id"], r["platform"]))


def table(rs):
    out = ["| Shuts down | In | Model | Where | Replacement named | Provider's page |",
           "|---|---|---|---|---|---|"]
    for r in rs:
        out.append("| {} | {} | [{}]({}) | {} | {} | {} |".format(
            r["shutdown"], "{} d".format(r["days_left"]), code(r["id"]), r["page"],
            where(r).replace("|", "/"), code(r["replacement"]) if r["replacement"] else "",
            "[source]({})".format(r["source"]) if r["source"] else ""))
    return "\n".join(out)


def counts(events):
    c = {"new": 0, "moved": 0, "withdrawn": 0}
    for e in events:
        if e["type"] in c:
            c[e["type"]] += 1
    return c


def release_text(pending, rows, today, first):
    c = counts(pending)
    soon = upcoming(rows, within=30)
    plural = lambda n, one, many: "{} {}".format(n, one if n == 1 else many)
    if first:
        title = "{}: first list. {} in the next 30 days".format(
            nice(today), plural(len(soon), "shutdown", "shutdowns"))
    else:
        title = "{}: {}, {} moved, {} withdrawn; {} in the next 30 days".format(
            nice(today), plural(c["new"], "new date", "new dates"), c["moved"], c["withdrawn"],
            plural(len(soon), "shutdown", "shutdowns"))
    body = []
    news = [e for e in pending if e["type"] in c]
    if news:
        body.append("## Changed since the last release\n")
        order = {"withdrawn": 0, "moved": 1, "new": 2}
        news.sort(key=lambda e: (order[e["type"]], e["provider"], e["shutdown"] or e["was"], e["id"]))
        body += [line(e) for e in news[:150]]
        if len(news) > 150:
            body.append("- and {} more in `data/shutdowns.json`.".format(len(news) - 150))
    elif not first:
        body.append("No provider we read published, moved or withdrew a shutdown date since the last release.")
    body.append("\n## Shutting down in the next 30 days ({})\n".format(len(soon)))
    body.append(table(soon) if soon else "Nothing we hold a date for.")
    body.append("\nAll {} dated shutdowns still ahead are in the README and in `data/shutdowns.json`.".format(
        len(upcoming(rows))))
    body.append(FOOT.replace("press **Unsubscribe** on this issue, or change", "change"))
    return title, "\n".join(body)


def readme_section(rows, today, issues, repo):
    ahead, soon = upcoming(rows), upcoming(rows, within=90)
    provs = {}
    for r in ahead:
        provs[r["provider"]] = provs.get(r["provider"], 0) + 1
    out = [START, "",
           "**As of {}: {} dated shutdowns still ahead across {} providers; {} in the next 30 days, {} in "
           "the next 90.**".format(nice(today), len(ahead), len(provs), len(upcoming(rows, within=30)), len(soon)),
           "", "### One provider only", "",
           "| Provider | Dated shutdowns ahead | Subscribe |", "|---|---|---|"]
    for p in sorted(provs, key=lambda p: (-provs[p], p)):
        n = issues.get(p)
        link = ("[issue #{}](https://github.com/{}/issues/{})".format(n, repo, n) if n and repo
                else "issue opens at the next run")
        out.append("| {} | {} | {} |".format(p.replace("|", "/"), provs[p], link))
    out += ["", "### The next 90 days", "", table(soon) if soon else "Nothing we hold a date for.", "", END]
    return "\n".join(out)


def put_section(text, section):
    if START in text and END in text:
        return text[:text.index(START)] + section + text[text.index(END) + len(END):]
    return text.rstrip("\n") + "\n\n" + section + "\n"


# ------------------------------------------------------------ GitHub

def gh(args, text=None):
    """Run the gh CLI; `text` goes in through a file, never the command line."""
    path = None
    if text is not None:
        fd, path = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        args = [a.replace("{file}", path) for a in args]
    try:
        p = subprocess.run(["gh"] + args, cwd=HERE, capture_output=True, text=True, timeout=120)
    finally:
        if path:
            os.unlink(path)
    if p.returncode != 0:
        raise RuntimeError("gh {} failed: {}".format(" ".join(args[:3]), (p.stderr or p.stdout)[-300:]))
    return p.stdout


def open_issues(run):
    got = json.loads(run(["issue", "list", "--state", "open", "--limit", "300", "--json", "number,title"]) or "[]")
    return {i["title"]: i["number"] for i in got}


def ensure_issue(run, provider, rows, have):
    title = issue_title(provider)
    if title in have:
        return have[title]
    out = run(["issue", "create", "--title", title, "--body-file", "{file}"], issue_body(provider, rows))
    n = int(out.strip().rstrip("/").rsplit("/", 1)[-1])
    try:
        run(["issue", "lock", str(n)])
    except RuntimeError:
        pass                                   # an unlocked issue still tells its subscribers
    have[title] = n
    return n


def last_release_day(run):
    """The newest release's tag, when it is one of ours (a date), else ''."""
    try:
        got = json.loads(run(["release", "list", "--limit", "5", "--json", "tagName"]) or "[]")
    except (RuntimeError, ValueError):
        return ""
    days = [g["tagName"] for g in got if re.match(r"^\d{4}-\d{2}-\d{2}$", g.get("tagName") or "")]
    return max(days) if days else ""


def release_due(last, today):
    return not last or days_between(today, last) >= RELEASE_EVERY_DAYS


# ------------------------------------------------------------ one run

def run_once(reg, state, today, apply=False, run=gh, repo="", force=False, say=print):
    """-> (new_state, files, report). Touches GitHub only through `run`, only when `apply`."""
    rows = flatten(reg, today)
    if len(rows) < 200:
        raise SystemExit("the registry holds {} records; that is not the registry".format(len(rows)))
    first = state is None
    if first:
        state = baseline(rows, today)
        events = []
        if apply:
            state["last_release"] = last_release_day(run)
    else:
        events, vals, told, ghosts = diff(state, rows, today)
        changes = [e for e in events if e["type"] != "due"]
        if len(changes) > HOLD_ABOVE and not force:
            raise SystemExit("{} dates changed in one run. That is our reading, not the providers: "
                             "nothing was told and nothing was kept. Look, then run with --force."
                             .format(len(changes)))
        state = dict(state, vals=vals, told=told, ghosts=ghosts)
        state["pending"] = (state.get("pending") or []) + [e for e in events if e["type"] != "due"]
    issues = dict(state.get("issues") or {})
    report = {"first": first, "events": len(events), "comments": 0, "issues_opened": 0, "release": ""}

    by_provider = {}
    for e in events:
        by_provider.setdefault(e["provider"], []).append(e)
    wanted = sorted(set(by_provider) | {r["provider"] for r in upcoming(rows)})
    if apply and (by_provider or any(p not in issues for p in wanted)):
        have = open_issues(run)
        before = len(have)
        for p in wanted:
            issues[p] = ensure_issue(run, p, rows, have)
        report["issues_opened"] = len(have) - before
        for p in sorted(by_provider):
            run(["issue", "comment", str(issues[p]), "--body-file", "{file}"], comment_text(by_provider[p]))
            report["comments"] += 1
    elif not apply:
        for p in sorted(by_provider):
            say("--- would comment on the {} issue:\n{}\n".format(p, comment_text(by_provider[p])))

    never = first and not state.get("last_release")
    if release_due(state.get("last_release"), today):
        title, body = release_text(state.get("pending") or [], rows, today, never)
        if apply:
            try:
                run(["release", "create", today, "--title", title, "--notes-file", "{file}"], body)
            except RuntimeError:
                # Today's release is already there (an earlier run made it and
                # then failed before its state was kept): that is not an error.
                if last_release_day(run) != today:
                    raise
            state["last_release"], state["pending"] = today, []
        else:
            say("--- would cut release {}: {}\n{}\n".format(today, title, body[:1500]))
        report["release"] = title
    state["issues"] = issues

    ahead = [{k: r[k] for k in ("shutdown", "id", "provider", "platform", "version", "replacement",
                                "source", "quote", "checked", "page")} for r in upcoming(rows)]
    files = {
        SNAPSHOT: json.dumps({"as_of": today, "about": SITE + "/models/", "note":
                              "Dated shutdowns still ahead. Each row is one provider's own statement; "
                              "quote is the passage on source that says so.", "shutdowns": ahead},
                             indent=1, ensure_ascii=False) + "\n",
        STATE: json.dumps(state, indent=0, ensure_ascii=False, sort_keys=True) + "\n",
    }
    try:
        text = open(README, encoding="utf-8").read()
    except OSError:
        text = ""
    files[README] = put_section(text, readme_section(rows, today, issues, repo))
    return state, files, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--registry")
    ap.add_argument("--today")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    today = a.today or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    reg = json.load(open(a.registry, encoding="utf-8")) if a.registry else fetch()
    try:
        state = json.load(open(STATE, encoding="utf-8"))
    except (OSError, ValueError):
        state = None
    state, files, report = run_once(reg, state, today, apply=a.apply,
                                    repo=os.environ.get("GITHUB_REPOSITORY", ""), force=a.force)
    if a.apply:
        for path, text in files.items():
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
