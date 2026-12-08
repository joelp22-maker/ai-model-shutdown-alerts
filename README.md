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

**As of 8 Dec 2026: 267 dated shutdowns still ahead across 10 providers; 40 in the next 30 days, 126 in the next 90.**

### One provider only

| Provider | Dated shutdowns ahead | Subscribe |
|---|---|---|
| Microsoft Azure / Foundry | 139 | [issue #7](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/7) |
| OpenAI | 59 | [issue #9](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/9) |
| AWS Bedrock | 37 | [issue #1](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/1) |
| Google (Vertex AI) | 8 | [issue #5](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/5) |
| Google (Gemini Developer API) | 7 | [issue #4](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/4) |
| Mistral AI | 6 | [issue #8](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/8) |
| IBM watsonx.ai | 5 | [issue #6](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/6) |
| Together AI | 4 | [issue #10](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/10) |
| Anthropic | 1 | [issue #2](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/2) |
| Google (Agent Platform — partner models) | 1 | [issue #3](https://github.com/joelp22-maker/ai-model-shutdown-alerts/issues/3) |

### The next 90 days

| Shuts down | In | Model | Where | Replacement named | Provider's page |
|---|---|---|---|---|---|
| 2026-12-08 | 0 d | [`gpt-chat-latest`](https://referencesource.org/models/gpt-chat-latest/) | Microsoft Azure / Foundry, version 2026-05-28 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-09 | 1 d | [`Ministral-3B`](https://referencesource.org/models/ministral-3b/) | Microsoft Azure / Foundry | `ministral-ministral-4b-instruct` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-09 | 1 d | [`mistral-medium-2505`](https://referencesource.org/models/mistral-medium-2505/) | Microsoft Azure / Foundry | `mistral-medium-3-5` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-09 | 1 d | [`deepseek-ai/DeepSeek-V4-Pro-0813`](https://referencesource.org/models/deepseek-v4-pro-0813/) | Together AI serverless inference | `deepseek-ai/DeepSeek-V4.1-Flash-1017` | [source](https://docs.together.ai/docs/deprecations.md) |
| 2026-12-09 | 1 d | [`openai/gpt-oss-120b`](https://referencesource.org/models/gpt-oss-120b/) | Together AI serverless inference | `zai-org/GLM-5.3-Flash` | [source](https://docs.together.ai/docs/deprecations.md) |
| 2026-12-09 | 1 d | [`thinkingmachines/Inkling`](https://referencesource.org/models/inkling/) | Together AI serverless inference | `thinkingmachines/Inkling-2-Small` | [source](https://docs.together.ai/docs/deprecations.md) |
| 2026-12-09 | 1 d | [`together/Tev1-4B-experimental`](https://referencesource.org/models/tev1-4b-experimental/) | Together AI serverless inference |  | [source](https://docs.together.ai/docs/deprecations.md) |
| 2026-12-11 | 3 d | [`gpt-5-2025-08-07`](https://referencesource.org/models/gpt-5/) | OpenAI | `gpt-6.2-sol` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-2025-08-07`](https://referencesource.org/models/gpt-5-2025-08-07/) | OpenAI | `gpt-6.2-sol` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-mini-2025-08-07`](https://referencesource.org/models/gpt-5-mini/) | OpenAI | `gpt-6.1-terra` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-mini-2025-08-07`](https://referencesource.org/models/gpt-5-mini-2025-08-07/) | OpenAI | `gpt-6.1-terra` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-nano-2025-08-07`](https://referencesource.org/models/gpt-5-nano/) | OpenAI | `gpt-6-luna` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-nano-2025-08-07`](https://referencesource.org/models/gpt-5-nano-2025-08-07/) | OpenAI | `gpt-6-luna` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-pro-2025-10-06`](https://referencesource.org/models/gpt-5-pro/) | OpenAI | `gpt-6.2-sol (reasoning.mode: pro) in the Responses API` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`gpt-5-pro-2025-10-06`](https://referencesource.org/models/gpt-5-pro-2025-10-06/) | OpenAI | `gpt-6.2-sol (reasoning.mode: pro) in the Responses API` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`o3-2025-04-16`](https://referencesource.org/models/o3/) | OpenAI | `gpt-6.2-sol` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`o3-2025-04-16`](https://referencesource.org/models/o3-2025-04-16/) | OpenAI | `gpt-6.2-sol` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`o3-pro-2025-06-10`](https://referencesource.org/models/o3-pro/) | OpenAI | `gpt-6.2-sol (reasoning.mode: pro) in the Responses API` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-11 | 3 d | [`o3-pro-2025-06-10`](https://referencesource.org/models/o3-pro-2025-06-10/) | OpenAI | `gpt-6.2-sol (reasoning.mode: pro) in the Responses API` | [source](https://platform.openai.com/docs/deprecations) |
| 2026-12-13 | 5 d | [`gemini-live-2.5-flash-native-audio`](https://referencesource.org/models/gemini-live-2.5-flash-native-audio/) | Google (Vertex AI) | `gemini-3.8-live` | [source](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versioning) |
| 2026-12-15 | 7 d | [`Cohere-parse-v5`](https://referencesource.org/models/cohere-parse-v5/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-15 | 7 d | [`DeepSeek-V4-Pro-0813`](https://referencesource.org/models/deepseek-v4-pro-0813/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-15 | 7 d | [`DeepSeek-V4.1-Flash`](https://referencesource.org/models/deepseek-v4.1-flash/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-15 | 7 d | [`tts`](https://referencesource.org/models/tts/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-15 | 7 d | [`tts-hd`](https://referencesource.org/models/tts-hd/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-15 | 7 d | [`whisper`](https://referencesource.org/models/whisper/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2026-12-18 | 10 d | [`gemini-2.5-flash-preview-tts`](https://referencesource.org/models/gemini-2.5-flash-preview-tts/) | Google (Gemini Developer API), Gemini Developer API (ai.google.dev) |  | [source](https://aistudio.google.com/docs/deprecations) |
| 2026-12-18 | 10 d | [`gemini-2.5-pro-preview-tts`](https://referencesource.org/models/gemini-2.5-pro-preview-tts/) | Google (Gemini Developer API), Gemini Developer API (ai.google.dev) |  | [source](https://aistudio.google.com/docs/deprecations) |
| 2026-12-18 | 10 d | [`gemini-3.1-flash-tts-preview`](https://referencesource.org/models/gemini-3.1-flash-tts-preview/) | Google (Gemini Developer API), Gemini Developer API (ai.google.dev) |  | [source](https://aistudio.google.com/docs/deprecations) |
| 2026-12-31 | 23 d | [`codestral-2508`](https://referencesource.org/models/codestral-2508/) | Mistral AI |  | [source](https://docs.mistral.ai/getting-started/models/models_overview/) |
| 2027-01-05 | 28 d | [`FLUX-1.1-pro`](https://referencesource.org/models/flux-1.1-pro/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-05 | 28 d | [`FLUX.1-Kontext-pro`](https://referencesource.org/models/flux.1-kontext-pro/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-03-20`](https://referencesource.org/models/gpt-4o-mini-tts/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-03-20`](https://referencesource.org/models/gpt-4o-mini-tts-2025-03-20/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-03-20`](https://referencesource.org/models/gpt-4o-mini-tts-2025-12-15/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-12-15`](https://referencesource.org/models/gpt-4o-mini-tts/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-12-15`](https://referencesource.org/models/gpt-4o-mini-tts-2025-03-20/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`gpt-4o-mini-tts-2025-12-15`](https://referencesource.org/models/gpt-4o-mini-tts-2025-12-15/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`tts-1`](https://referencesource.org/models/tts-1/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-06 | 29 d | [`tts-1-hd`](https://referencesource.org/models/tts-1-hd/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-08 | 31 d | [`anthropic.claude-opus-4-1-20250805-v1:0`](https://referencesource.org/models/claude-opus-4-1-20250805/) | AWS Bedrock |  | [source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) |
| 2027-01-12 | 35 d | [`ibm/slate-125m-english-rtrvr-v2`](https://referencesource.org/models/slate-125m-english-rtrvr-v2/) | IBM watsonx.ai, watsonx.ai embedding models (Dallas, Frankfurt, London, Tokyo, Sydney, Toronto, AWS Mumbai, AWS GovCloud data centers) | `granite-embedding-278m-multilingual, multilingual-e5-large` | [source](https://www.ibm.com/docs/en/watsonx/saas?topic=models-foundation-model-lifecycle) |
| 2027-01-12 | 35 d | [`ibm/slate-30m-english-rtrvr-v2`](https://referencesource.org/models/slate-30m-english-rtrvr-v2/) | IBM watsonx.ai, watsonx.ai embedding models (Frankfurt, London, Tokyo, Sydney, Toronto, AWS Mumbai, AWS GovCloud data centers; Dallas data center only) | `granite-embedding-278m-multilingual, multilingual-e5-large` | [source](https://www.ibm.com/docs/en/watsonx/saas?topic=models-foundation-model-lifecycle) |
| 2027-01-12 | 35 d | [`mistralai/mistral-large-2512`](https://referencesource.org/models/mistral-large-2512/) | IBM watsonx.ai, watsonx.ai multitenant deployment (Dallas data center) | `mistral-large-2512 on Deploy on demand` | [source](https://www.ibm.com/docs/en/watsonx/saas?topic=models-foundation-model-lifecycle) |
| 2027-01-12 | 35 d | [`mistralai/mistral-medium-2505`](https://referencesource.org/models/mistral-medium-2505/) | IBM watsonx.ai, watsonx.ai multitenant deployment (Dallas, Frankfurt, Tokyo data centers) | `mistral-medium-2508 on Deploy on demand` | [source](https://www.ibm.com/docs/en/watsonx/saas?topic=models-foundation-model-lifecycle) |
| 2027-01-12 | 35 d | [`sentence-transformers/all-minilm-l6-v2`](https://referencesource.org/models/all-minilm-l6-v2/) | IBM watsonx.ai, watsonx.ai embedding models (Dallas, Frankfurt, London, Tokyo data centers) | `granite-embedding-278m-multilingual, multilingual-e5-large` | [source](https://www.ibm.com/docs/en/watsonx/saas?topic=models-foundation-model-lifecycle) |
| 2027-01-12 | 35 d | [`gpt-chat-latest`](https://referencesource.org/models/gpt-chat-latest/) | Microsoft Azure / Foundry, version 2026-08-06 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-14 | 37 d | [`gpt-4o`](https://referencesource.org/models/gpt-4o/) | Microsoft Azure / Foundry, version 2024-05-13 | `gpt-5.1 (2025-11-13)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-14 | 37 d | [`gpt-4.1`](https://referencesource.org/models/gpt-4.1/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4.1-2025-04-14`](https://referencesource.org/models/gpt-4.1-2025-04-14/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4.1-mini`](https://referencesource.org/models/gpt-4.1-mini/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4.1-mini-2025-04-14`](https://referencesource.org/models/gpt-4.1-mini-2025-04-14/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o`](https://referencesource.org/models/gpt-4o/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-2024-08-06`](https://referencesource.org/models/gpt-4o-2024-08-06/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-2024-08-06`](https://referencesource.org/models/gpt-4o-2024-11-20/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-2024-11-20`](https://referencesource.org/models/gpt-4o-2024-08-06/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-2024-11-20`](https://referencesource.org/models/gpt-4o-2024-11-20/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-mini`](https://referencesource.org/models/gpt-4o-mini/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-14 | 37 d | [`gpt-4o-mini-2024-07-18`](https://referencesource.org/models/gpt-4o-mini-2024-07-18/) | OpenAI | `gpt-6-luna` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-15 | 38 d | [`claude-opus-5-5-fast`](https://referencesource.org/models/claude-opus-5-5-fast/) | Microsoft Azure / Foundry, Microsoft Foundry — version 2, hosted on Azure |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-17 | 40 d | [`Phi-4`](https://referencesource.org/models/phi-4/) | Microsoft Azure / Foundry | `microsoft--phi-4 (Foundry Managed Compute)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-17 | 40 d | [`Phi-4-mini-instruct`](https://referencesource.org/models/phi-4-mini-instruct/) | Microsoft Azure / Foundry | `microsoft--phi-4 (Foundry Managed Compute)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-17 | 40 d | [`Phi-4-mini-reasoning`](https://referencesource.org/models/phi-4-mini-reasoning/) | Microsoft Azure / Foundry | `microsoft--phi-4 (Foundry Managed Compute)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-17 | 40 d | [`Phi-4-multimodal-instruct`](https://referencesource.org/models/phi-4-multimodal-instruct/) | Microsoft Azure / Foundry | `microsoft--phi-4 (Foundry Managed Compute)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-17 | 40 d | [`Phi-4-reasoning`](https://referencesource.org/models/phi-4-reasoning/) | Microsoft Azure / Foundry | `microsoft--phi-4 (Foundry Managed Compute)` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`FLUX.2-flex`](https://referencesource.org/models/flux.2-flex/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`FLUX.2-pro`](https://referencesource.org/models/flux.2-pro/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`gpt-4o-mini-transcribe`](https://referencesource.org/models/gpt-4o-mini-transcribe/) | Microsoft Azure / Foundry, version 2025-03-20 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`gpt-4o-mini-tts`](https://referencesource.org/models/gpt-4o-mini-tts/) | Microsoft Azure / Foundry, version 2025-03-20 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`gpt-realtime-2`](https://referencesource.org/models/gpt-realtime-2/) | Microsoft Azure / Foundry | `gpt-realtime-2.1` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-20 | 43 d | [`gpt-4o-audio`](https://referencesource.org/models/gpt-4o-audio/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-4o-mini-audio`](https://referencesource.org/models/gpt-4o-mini-audio/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-4o-mini-realtime`](https://referencesource.org/models/gpt-4o-mini-realtime/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-4o-mini-transcribe-2025-03-20`](https://referencesource.org/models/gpt-4o-mini-transcribe-2025-03-20/) | OpenAI | `gpt-4o-mini-transcribe-2025-12-15` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-4o-realtime`](https://referencesource.org/models/gpt-4o-realtime/) | OpenAI | `gpt-realtime-2.1` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-audio`](https://referencesource.org/models/gpt-audio/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-audio`](https://referencesource.org/models/gpt-audio-2025-08-28/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-audio-mini`](https://referencesource.org/models/gpt-audio-mini/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-audio-mini`](https://referencesource.org/models/gpt-audio-mini-2025-12-15/) | OpenAI | `gpt-audio-1.5` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-realtime`](https://referencesource.org/models/gpt-realtime/) | OpenAI | `gpt-realtime-2.1` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-realtime`](https://referencesource.org/models/gpt-realtime-2025-08-28/) | OpenAI | `gpt-realtime-2.1` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-realtime-mini`](https://referencesource.org/models/gpt-realtime-mini/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-20 | 43 d | [`gpt-realtime-mini`](https://referencesource.org/models/gpt-realtime-mini-2025-12-15/) | OpenAI | `gpt-realtime-2.1-mini` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-01-22 | 45 d | [`claude-opus-4-5-20251101`](https://referencesource.org/models/claude-opus-4-5-20251101/) | Anthropic API / Claude Platform on AWS / Microsoft Foundry | `claude-opus-5-5` | [source](https://platform.claude.com/docs/en/about-claude/model-deprecations.md) |
| 2027-01-22 | 45 d | [`claude-opus-4-5`](https://referencesource.org/models/claude-opus-4-5/) | Google (Agent Platform — partner models), Gemini Enterprise Agent Platform, Model as a Service (partner models) |  | [source](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/partner-models) |
| 2027-01-23 | 46 d | [`Cohere-Embed-V5-Fast`](https://referencesource.org/models/cohere-embed-v5-fast/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-23 | 46 d | [`Cohere-Embed-V5-Pro`](https://referencesource.org/models/cohere-embed-v5-pro/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-26 | 49 d | [`Kimi-K2.5`](https://referencesource.org/models/kimi-k2.5/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-27 | 50 d | [`model-router`](https://referencesource.org/models/model-router/) | Microsoft Azure / Foundry, version 2025-05-19 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-27 | 50 d | [`model-router`](https://referencesource.org/models/model-router/) | Microsoft Azure / Foundry, version 2025-08-07 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-01-28 | 51 d | [`gemini-3.6-flash`](https://referencesource.org/models/gemini-3.6-flash/) | Google (Vertex AI) | `gemini-4-hydrogen` | [source](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versioning) |
| 2027-01-28 | 51 d | [`gemini-3.7-flash`](https://referencesource.org/models/gemini-3.7-flash/) | Google (Vertex AI) | `gemini-4-hydrogen` | [source](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versioning) |
| 2027-02-01 | 55 d | [`gpt-5.5-cyber-preview`](https://referencesource.org/models/gpt-5.5-cyber-preview/) | OpenAI |  | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-02 | 56 d | [`claude-opus-4-6`](https://referencesource.org/models/claude-opus-4-6/) | Microsoft Azure / Foundry, Microsoft Foundry — version 1, hosted on Anthropic infrastructure |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-02 | 56 d | [`gpt-chat-latest`](https://referencesource.org/models/gpt-chat-latest/) | Microsoft Azure / Foundry, version 2026-10-07 |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-03 | 57 d | [`Llama-3.3-70B-Instruct`](https://referencesource.org/models/llama-3.3-70b-instruct/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-03 | 57 d | [`Llama-4-Maverick-17B-128E-Instruct-FP8`](https://referencesource.org/models/llama-4-maverick-17b-128e-instruct-fp8/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-03 | 57 d | [`Llama-4-Scout-17B-16E-Instruct`](https://referencesource.org/models/llama-4-scout-17b-16e-instruct/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-03 | 57 d | [`grok-4`](https://referencesource.org/models/grok-4/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-03 | 57 d | [`grok-code-fast-1`](https://referencesource.org/models/grok-code-fast-1/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-04 | 58 d | [`Microsoft-Decision-1`](https://referencesource.org/models/microsoft-decision-1/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-09 | 63 d | [`gpt-5`](https://referencesource.org/models/gpt-5/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-09 | 63 d | [`gpt-5-nano`](https://referencesource.org/models/gpt-5-nano/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-10 | 64 d | [`claude-sonnet-4-6`](https://referencesource.org/models/claude-sonnet-4-6/) | Microsoft Azure / Foundry, Microsoft Foundry — version 1, hosted on Anthropic infrastructure |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-10 | 64 d | [`gpt-image-2-2026-04-21`](https://referencesource.org/models/gpt-image-2/) | OpenAI | `gpt-image-2.6-sunburst or gpt-image-2.6-flare` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-10 | 64 d | [`gpt-image-2-2026-04-21`](https://referencesource.org/models/gpt-image-2-2026-04-21/) | OpenAI | `gpt-image-2.6-sunburst or gpt-image-2.6-flare` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-12 | 66 d | [`Cohere-rerank-v5-fast`](https://referencesource.org/models/cohere-rerank-v5-fast/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-12 | 66 d | [`Cohere-rerank-v5-pro`](https://referencesource.org/models/cohere-rerank-v5-pro/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`Codestral-2501`](https://referencesource.org/models/codestral-2501/) | Microsoft Azure / Foundry | `mistral-large-4-latest` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`Cohere-embed-v3-english`](https://referencesource.org/models/cohere-embed-v3-english/) | Microsoft Azure / Foundry | `Cohere-embed-v5-fast, Cohere-embed-v5-pro` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`Cohere-embed-v3-multilingual`](https://referencesource.org/models/cohere-embed-v3-multilingual/) | Microsoft Azure / Foundry | `Cohere-embed-v5-fast, Cohere-embed-v5-pro` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`cohere-command-a`](https://referencesource.org/models/cohere-command-a/) | Microsoft Azure / Foundry | `coherelabs-command-a-plus-05-2026-fp8, coherelabs-command-a-plus-05-2026-bf16, coherelabs-command-a-plus-05-2026-w4a4` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`mistral-document-ai-2512`](https://referencesource.org/models/mistral-document-ai-2512/) | Microsoft Azure / Foundry | `mistral-ocr-4-0` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-15 | 69 d | [`mistral-small-2503`](https://referencesource.org/models/mistral-small-2503/) | Microsoft Azure / Foundry | `mistralai-mistral-small-4-119b-2603` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-22 | 76 d | [`claude-haiku-4-5`](https://referencesource.org/models/claude-haiku-4-5/) | Microsoft Azure / Foundry | `claude-haiku-5-5` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-22 | 76 d | [`claude-opus-4-5`](https://referencesource.org/models/claude-opus-4-5/) | Microsoft Azure / Foundry, Microsoft Foundry — version 1, hosted on Anthropic infrastructure | `claude-opus-5-5` | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-26 | 80 d | [`gpt-4o-transcribe`](https://referencesource.org/models/gpt-4o-transcribe/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-02-26 | 80 d | [`gpt-4o-mini-transcribe`](https://referencesource.org/models/gpt-4o-mini-transcribe/) | OpenAI | `gpt-live-transcribe or gpt-transcribe` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-26 | 80 d | [`gpt-4o-mini-transcribe`](https://referencesource.org/models/gpt-4o-mini-transcribe-2025-12-15/) | OpenAI | `gpt-live-transcribe or gpt-transcribe` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-26 | 80 d | [`gpt-4o-transcribe`](https://referencesource.org/models/gpt-4o-transcribe/) | OpenAI | `gpt-live-transcribe or gpt-transcribe` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-26 | 80 d | [`gpt-4o-transcribe-diarize`](https://referencesource.org/models/gpt-4o-transcribe-diarize/) | OpenAI | `gpt-live-transcribe or gpt-transcribe` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-02-26 | 80 d | [`whisper-1`](https://referencesource.org/models/whisper-1/) | OpenAI | `gpt-live-transcribe or gpt-transcribe` | [source](https://developers.openai.com/api/docs/deprecations.md) |
| 2027-03-02 | 84 d | [`MAI-Thinking-1`](https://referencesource.org/models/mai-thinking-1/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-03-02 | 84 d | [`gpt-audio`](https://referencesource.org/models/gpt-audio/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-03-02 | 84 d | [`gpt-realtime`](https://referencesource.org/models/gpt-realtime/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |
| 2027-03-06 | 88 d | [`DeepSeek-V4.1-Flash-1017`](https://referencesource.org/models/deepseek-v4.1-flash-1017/) | Microsoft Azure / Foundry |  | [source](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) |

<!-- upcoming:end -->

## The data

`data/shutdowns.json` holds every dated shutdown still ahead, soonest first, with the source page and the quoted passage. It is rebuilt from <https://referencesource.org/models/index.json>, which also holds the models already gone. Facts and short attributed quotes from each provider's documentation; this compilation is CC0-1.0. The code is MIT.

Made by [referencesource.org](https://referencesource.org/models/): reference facts with the source quoted, re-checked on a schedule. Something wrong or missing? Open an issue.
