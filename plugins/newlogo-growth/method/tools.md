# Optional tools

Two Python scripts make parts of the audit faster and more exact. They are not part of the plugin and do not come with it. They live in the `tools/` folder of the plugin's source repository and run only from a copy of that folder the user keeps on their own machine. That folder's README gives the exact way to run each one and every option it takes.

Every check works without them. Use a tool when the user has it, and the fallback otherwise.

## Finding the tools

If a tool would help and the user has not said where it is, ask once whether they have a copy of the repository and where it is. Do not search the user's machine for it. If they do not have one, use the fallback and say in the coverage line that the tool was not used. Do not ask again in the same run.

Before running a tool, read the README in the user's tools folder for how to run it, and ask the user before the first run.

## The AI-answer probe: what AI assistants say

Asks Claude, ChatGPT, Perplexity and Gemini the buyer questions with search turned on, several runs each, and reports per assistant whether the company is named in a majority of runs, its rank among named vendors, the sentence that describes it and the sources cited. Which accounts it uses is set up by the user, as that README describes.

Give it the company name, its other names, three to five competitors, a file with the five buyer questions one per line, three runs, and an output file in the run's notes. Run one question once first as a smoke test. Report which assistants ran, by which route, and which were skipped, and run only the assistants the user chose for this run.

**Fallback.** Use a connected `~~AI visibility` tool (CONNECTORS.md). If there is none, use search-engine results for the same questions and label those findings `directional`. Never answer a buyer question from your own training knowledge as a stand-in for an assistant. If nothing can be queried, score the surface `needs data`.

## The CRM profiler: reading CRM exports

Profiles CRM opportunity exports: what each file holds, whether the files agree, where the closed definition changed, and win rates by team, segment, source and partner inside one consistent window, with counts and intervals.

Give it the closed-opportunity export, and the open-pipeline, stage-history and contact-role exports when the user has them. Write its report and its data file to the run's notes. It can leave out teams outside the audit's scope and take a start date for the analysis window when sales operations gives one.

Its output holds client data. Keep it in the run's working directory, never in the plugin or a public file.

**Fallback.** Work through the checks in layers.md ("Reading CRM exports") on the files yourself, writing whatever analysis code the environment allows, and produce the same tables: the inventory, the reconciliation between files, outcomes by quarter, the definition break and analysis window, the standard cuts with counts and intervals, the loss mix, buyer-role and stage tables, and open pipeline. Keep the code and its output with the run's notes.
