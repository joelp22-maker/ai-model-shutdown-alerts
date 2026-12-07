# AI model shutdown alerts

Be told by GitHub, with no sign-up anywhere else, when a hosted AI model's shutdown date is published, moved or withdrawn: OpenAI, Azure, AWS Bedrock, Google Gemini and Vertex AI, Anthropic, Mistral, Together AI, Groq and more, each date carrying the provider's own page and the passage on it that says so.

## How to be told

**Everything, once a week.** Press **Watch** at the top of this page, choose **Custom**, tick **Releases**, press **Apply**. GitHub then sends you one release a week: the dates that were published, moved or withdrawn that week, and every model shutting down in the next 30 days.

**One provider, the day it happens.** Open that provider's issue from the table below and press **Subscribe**. A notice is posted there the day the provider publishes, moves or withdraws a date, and again 30, 7 and 1 day(s) before each shutdown. The issues are locked, so nobody but this repository's own job can post to you.

**Only the models your own code calls.** Paste their ids at <https://referencesource.org/models/watch/> for a page, a feed and a README badge of just those, or have them told to a Slack, Discord, Google Chat or ntfy channel. To fail a build instead, use the [`model-retirement-check`](https://github.com/joelp22-maker/model-retirement-check) Action or `npx model-pin-check`.

To stop, change **Watch** back or press **Unsubscribe** on the issue. We never learn who you are: GitHub holds the subscription, not us.

## What is and is not sent

- A notice is sent when a date is **new**, **different** or **gone**, and when a date comes within 30, 7 and 1 day(s). Nothing is sent because we re-read a page and found it the same.
- Every notice is posted by software (`alerts.py`, run hourly by the workflow in this repository) and says so.
- The dates and quoted passages are the providers' own, as of the day we last read each page. A provider can move a date before we read it again, and a platform we do not read can differ. Check the linked page before acting on a date; this is a reading of public documentation, not advice.
- "Withdrawn" means the date is no longer on the provider's page as we read it. It is not a promise that the model stays.

## The dates

<!-- upcoming:start -->

The table is filled in by the first scheduled run.

<!-- upcoming:end -->

## The data

`data/shutdowns.json` holds every dated shutdown still ahead, soonest first, with the source page and the quoted passage. It is rebuilt from <https://referencesource.org/models/index.json>, which also holds the models already gone. Facts and short attributed quotes from each provider's documentation; this compilation is CC0-1.0. The code is MIT.

Made by [referencesource.org](https://referencesource.org/models/): reference facts with the source quoted, re-checked on a schedule. Something wrong or missing? Open an issue.
