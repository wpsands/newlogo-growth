# Optional helpers

Two helpers make parts of the audit faster and more exact: an AI-answer probe and a CRM profiler. Neither is part of the plugin. Some users have their own versions; most do not.

Every check works without them. Use a helper when the user says they have one, and the fallback otherwise.

## When to use a helper

Use a helper only when the user mentions it or confirms they have it. If a helper would help and the user has not mentioned one, ask once. If they do not have it, use the fallback and say in the coverage line that the helper was not used. Do not ask again in the same run, and do not look for one on your own.

Follow the user's own instructions for running their helper, and ask the user before the first run.

## The AI-answer probe: what AI assistants say

Asks Claude, ChatGPT, Perplexity and Gemini the buyer questions with search turned on, several runs each, and reports per assistant whether the company is named in a majority of runs, its rank among named vendors, the sentence that describes it and the sources cited. The user decides which assistants it uses.

Give it the company name, its other names, three to five competitors, the five buyer questions and three runs, and keep its output with the run's notes. Run one question once first as a smoke test. Report which assistants ran and which were skipped, and run only the assistants the user chose for this run.

**Fallback.** Use a connected `~~AI visibility` tool (CONNECTORS.md). If there is none, use search-engine results for the same questions and label those findings `directional`. Never answer a buyer question from your own training knowledge as a stand-in for an assistant. If nothing can be queried, score the surface `needs data`.

## The CRM profiler: reading CRM reports

Profiles CRM opportunity reports: what each one holds, whether they agree, where the closed definition changed, and win rates by team, segment, source and partner inside one consistent window, with counts and intervals.

Give it the closed-opportunity report, and the open-pipeline, stage-history and contact-role reports when the user has them. Keep its results with the run's notes. It can leave out teams outside the audit's scope and take a start date for the analysis window when sales operations gives one.

Its results hold client data. Keep them with the run's notes, never in the plugin or a public document.

**Fallback.** Work through the checks in layers.md ("Reading CRM exports") on the reports yourself, writing whatever analysis code the environment allows, and produce the same tables: the inventory, the reconciliation between reports, outcomes by quarter, the definition break and analysis window, the standard cuts with counts and intervals, the loss mix, buyer-role and stage tables, and open pipeline. Keep the code and its results with the run's notes.
