# Output formats

Two formats. The one-page teardown leads; the full report is the appendix that backs it. Deliver both by default. Deliver the teardown alone when the user asks for a one-pager.

Every output opens with a coverage line: which tools worked, which failed (with the error), which worked only partly or through a substitute, and which findings are therefore `directional`.

When the output will be public, both documents are public. Leave out anything from supplied data, and keep page-source details to what any visitor could see.

---

## A. One-page pipeline teardown

For a hiring manager, a founder, or a public post. Must fit on one page (about 650 words including the coverage line, one small table and one short play). Written to be read in two minutes.

The template is the quoted text below. Leave out the quote marks.

> # {Company}: where pipeline is leaking
> {date} · outside-in, public data only · by {author}
> Coverage: {tools used; tools unavailable and what that limits}
>
> **The constraint.** One or two sentences: the upstream layer that limits pipeline most, and the evidence.
>
> **What I found** (3 findings, one line each, each with its source)
> 1. {ICP / audience / messaging / offer finding} (source)
> 2. {second finding} (source)
> 3. {third finding} (source)
>
> **Story sync.** {x} of 10 buyer-facing surfaces tell the current story (owned {x} of 5, third-party {x} of 5). Biggest gap: {surface}.
>
> **The play I would run first**
> Segment · trigger · personas, then three or four "if this, then that" lines from the plays file, ending in the metric and the kill rule.
> Why it should work: one sentence (third-party citation with type label).
>
> **What I would run in the first 90 days**
> | # | Play or experiment | Pipeline metric | Review |
> | 1 | | | week {n} |
> | 2 | | | |
> | 3 | | | |
>
> **What I would need to confirm this.** {the 2 to 3 data sources that would turn inferences into facts}
>
> Method: New Logo Growth, a free pipeline audit by SandsDX

Rules for the teardown:
- Respectful and specific. Assume the team knows most of this; show the thing they may not have seen.
- Only `observed` findings and clearly labeled `inferred` ones. No `needs data` items presented as fact.
- No numbers about the company's internal performance; outside-in runs cannot see them.
- For a public post, remove anything that reads as confidential or as criticism of a named person.

---

## B. Full report

For client work and internal planning. Markdown; the user may ask for HTML or PDF.

Aim for 3,500 to 4,000 words of prose; table syntax and source lists do not count. Rough budget: coverage, summary, profile and scores 600; priorities 250; plays 1,250 (three full plays at about 400 words, plus one-liners); findings 1,250; parking lot, gaps and verify pass 350; sources as long as they need to be. If the report runs long, cut repetition between plays and findings first, then secondary branches in plays. Never cut a fact a finding or play depends on.

The template is the quoted text below. Leave out the quote marks.

> # Pipeline audit: {Company}
> {date} · {outside-in | outside-in + supplied data: list} · prepared with newlogo-growth
> Coverage: {tools used; tools unavailable; findings labeled directional as a result}
> Supplied data (only when data was supplied): {each file, its row count and date range; the population filter; the analysis window and why; the teams in scope; whether the files reconcile}
>
> ## Summary
> 3 to 5 sentences. The single biggest constraint on pipeline, in plain words, with the evidence that makes it the constraint here and one clause on what evidence would have pointed elsewhere. What changed in the last 12 months, if anything did. The top 3 priorities in one line each.
>
> ## Profile
> Stage: {stage} ({evidence}) · Motion: {motion} ({evidence})
> Stated ICP vs observed ICP, one line each.
>
> ## Layer scores
> | Layer | Score 0–3 | Why (finding IDs) |
> | ICP | | |
> | Audiences | | |
> | Messaging (story sync x of 10; owned x of 5; third-party x of 5) | | |
> | Offers | | |
> | Motion and channels | | |
> | Measurement | | |
>
> ## Priorities
> For each of the 3 to 5 priorities:
> ### {n}. {Root cause, stated plainly}
> - Findings: {IDs}
> - Pipeline effect: {metric} · Size: {accounts, deals or value touched, with counts, or "not sized"} · Impact {1–5} · Effort {S, M or L}
> - Play: {play name, below}
> - Depends on: {other priority, or none}
>
> ## Plays
> Full plays, in the play format with the test block, including the shape, baseline, volume and capacity lines, for the top three priorities. Each carries its third-party evidence. Priorities four and five, if any, get one line each: segment, first offer, metric. Internal fixes use the fix format from the plays file.
>
> ## Play assets
> For the first play (others on request), per the plays file: the list filter and expected count, a first-touch draft under 90 words, the outline of the offer, and a worked sample for up to three accounts when it can be built from public data. Drafts for review only.
>
> ## Findings
> P1 and P2 findings in the finding format, grouped by layer. Keep the finding to one sentence and the evidence to source and date. P3 findings go in a short list at the end of the section, one line each. Observed strengths are cited in the layer scores table, not listed as findings. The story sync table sits under Messaging.
>
> ## Parking lot
> One line per deferred item.
>
> Week 0: internal fixes that plays depend on but that are not priorities, one line each with owner and done criterion.
>
> ## What we could not see
> Each `needs data` item and the data or access that would resolve it. `needs data` findings live here, not in the findings tables.
>
> ## Verify pass
> Outcomes only, from the independent verifier: what was dropped, downgraded or corrected, what was re-derived from raw sources and held, and what could not be checked. Say whether the check was run by the `verifier` agent or as a separate pass in the same session.
>
> ## Sources
> Company sources: every page and query used, with dates.
> Third-party evidence: every citation used in plays and priorities, with its type label, year and source page (the quote appears where the citation is used) (analyst, consultancy, academic, public data, vendor-own, vendor-commissioned) and the date it was checked.
>
> Method: New Logo Growth, a free pipeline audit by SandsDX
