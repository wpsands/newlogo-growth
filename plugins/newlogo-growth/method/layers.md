# The six layers

Audit in this order. Each layer depends on the ones above it. Score each layer 0 to 3 (definitions at the end) and stop recommending downstream fixes when an upstream layer scores 0 or 1. Tool references use `~~category` placeholders; see CONNECTORS.md.

---

## 1. ICP: who actually buys

**Question:** Does the company aim at the accounts that actually buy and win, defined tightly enough to build a list from?

**Outside-in checks**
- Compare the stated ICP (front page, pricing page, about page, job posts) with the evidence of who buys: logos, case studies, review-site reviewer profiles, integrations, and customer job titles in testimonials.
- Use `~~enrichment` to firmographic-profile 10 to 20 visible customers (industry, size, region, tech stack). Note where they cluster and where the stated ICP is wider than that cluster.
- Look for situational fit, not only firmographics: what has to be true or have just happened for an account to buy (a new regulation, a security incident, a funding round, a new executive, a migration, a tool being sunset).
- Check whether the ICP could produce a named-account list. "Mid-market companies that care about security" cannot; "US healthcare providers with 500 to 5,000 employees running a certificate inventory in spreadsheets" can.

**Inside-out checks (if CRM data is supplied)**
- Win rate, deal size and cycle length by segment. Blended rates hide the real ICP.
- Closed-won accounts compared with the stated ICP. In many diagnostics, about half show a material mismatch.

**Common failures**
- Stated ICP is the market the company wants; actual customers are a different, narrower set.
- ICP described only by size and industry, with no trigger that makes an account ready now.
- Too many segments at once for the stage.

---

## 2. Audiences: who is in the room

**Question:** Within ICP accounts, does the company know who feels the problem, who signs, who blocks and who uses, and does it speak to each?

**Outside-in checks**
- Infer the buying committee from the product category, pricing tier, case-study quotes, job posts the company hires for, and the titles its content targets.
- Map which audiences the site, content and ads actually address. Note who is missing.
- Check whether the economic buyer and the person who feels the pain receive different arguments.
- For enterprise, check for distinct paths for security, procurement, IT and the business owner.

**Inside-out checks (if supplied)**
- Contact roles on won vs lost opportunities. Deals lost where a key role was never engaged.

**Common failures**
- One generic persona ("IT leaders").
- Messaging aimed at the signer while the person who feels the pain, and starts the search, is ignored.
- No content or offer for the blocker (security review, procurement, finance).

---

## 3. Messaging: the story each audience hears

**Question:** Does each audience get a clear, current story with proof, and is that story the same everywhere buyers meet it?

**Outside-in checks: the story sync check**

First write the current positioning in one sentence, from the front page and the most recent press release. Then score each of these ten surfaces `new` (current positioning), `mixed`, or `old` (a previous story still runs). Always use these ten, in this order, so story sync compares across companies and across reruns. A surface that cannot be checked is scored `needs data` and left out of the denominator, and the report says which.

Company-owned (5):
1. Front page, including its title tag and meta description, which search results and AI answers often quote (`~~web scraper`)
2. The main product or pricing page for the motion being audited
3. Press releases and newsroom, last six months
4. LinkedIn company page tagline and about text
5. Paid search ads and their landing pages (`~~SEO tool` paid research, or the Google Ads Transparency Center)

Third-party (5):
6. AI and search answers to five buyer questions in the category (an AI-answer probe if the user has one, or `~~AI visibility`; see "Optional helpers" below). Run each prompt 3+ times; report consensus only. Search-engine results alone are `directional`.
7. Review sites: G2, Gartner Peer Insights or TrustRadius, whichever the category uses; category placement and recent review language
8. Comparison and "alternatives" pages that rank for the company's name or category, including competitors' own comparison pages
9. Wikipedia and Crunchbase
10. Resellers, marketplaces or partner listings where buyers meet the product; for companies with none, analyst coverage (named reports and placements a public source states)

Outbound and the sales deck, if the user supplies samples, are scored separately and not counted in the ten.

A `mixed` surface counts as zero in the rate. Report the number of mixed surfaces beside it, for example `4 of 10 (3 mixed)`.

Report the **story sync rate** as `x of 10`, then owned `x of 5` and third-party `x of 5`. The gap between owned and third-party is usually the most useful number, because third-party surfaces are where buyers form shortlists.

AI-answer probes: prefer direct queries to the assistants buyers use (ChatGPT, Perplexity, Gemini, Claude). If only search-engine AI overviews are available, say so at the top of the output and label those findings `directional`. Never answer a buyer question from your own training knowledge as a stand-in for an assistant. If nothing can be queried, score the surface `needs data`.

**Optional helpers.** Some users have their own AI-answer probe or CRM profiler. Neither is part of the plugin and every check works without them. If one would help and the user has not mentioned it, ask once, and do not look for one on your own. Follow the user's instructions for running it, ask before the first run, and use only the assistants the user chose. For the AI-answer probe, give it the company name, its other names, three to five competitors, the five buyer questions and three runs. If the user has no helper, use the fallback and say so in the coverage line. A CRM profile holds client data: keep it with the run's notes, never in a public document.

**Also check**
- Can a buyer tell within 10 seconds what the company does, for whom, and why now?
- Is each claim backed by proof a skeptic would accept (named customer, number with source, third-party validation)?
- Does the language match how buyers describe the problem, or only how the company describes its product?
- Competitive framing: what the 3 to 5 closest competitors claim, and whether this company's story is distinguishable from theirs.

**Common failures**
- Repositioning lag: new story on the front page, old story in AI answers, review sites, ads and outbound.
- Feature lists in place of a problem the audience recognizes.
- Proof that is generic ("trusted by leading companies").

---

## 4. Offers: what each audience is asked to do

**Question:** At each stage of the buying journey, is there an offer worth the buyer's time and matched to their readiness?

**Outside-in checks**
- List every call to action on the site, in ads and in visible outbound. Map each to a stage: unaware, problem-aware, evaluating, ready to buy.
- Check for an offer at each stage. A company whose only offer is "Book a demo" has nothing for the large share of its ICP that is not in market at any one time (see E-04 in evidence.md, a heuristic, not a measured rate).
- Judge each offer on four tests:
  1. **Value before commitment.** Does the buyer get something useful (a diagnosis, a benchmark, a working result) before they give their time?
  2. **Cost to the buyer.** How much time, data, or internal political capital does accepting it take? Lower is better at early stages.
  3. **Fit to audience.** Is it built for a specific audience from layer 2, or for everyone?
  4. **Path to pipeline.** Does accepting it create a natural reason for a sales conversation, and is that hand-off defined?
- For product-led and hybrid: what the free or self-serve offer gives, and what moves a high-fit user toward sales.

**The strongest first offer depends on the motion**

Judge the first offer, the one for a buyer who is not ready for a sales conversation, against the motion in the profile:

| Motion | Strongest first offer | Then |
|---|---|---|
| Sales-led | A short diagnostic or assessment that tells the buyer something true about their own situation. The first look is free; the full answer is paid or comes with a conversation. | A conversation about the diagnosis, then a scoped pilot with a success criterion agreed up front |
| Product-led | The product itself: a free plan, a trial without a card, or an interactive tour that reaches a working result fast | A defined route from high-fit users to a human, triggered by usage or account fit |
| Hybrid | Both, routed by fit: frictionless self-serve for small buyers, a diagnostic for high-fit accounts | Self-serve buyers who match the ICP are offered the diagnostic or a human |
| Seed or early Series A without a diagnostic yet | A benchmark or calculator grounded in sourced data, or founder-led teardowns | A founder conversation |

**Gated content is weak by default.** An ebook, report or webinar behind a form counts as an offer only when it tells the buyer something about their own situation (a diagnosis, a benchmark against peers). Information alone does not pass the value-before-commitment test. A form fill never counts as pipeline.

**Pricing is judged by stage**
- Seed to Series B, and any product-led motion: no visible price or range is a P2 finding. Buyers at these stages expect to see one.
- Mid-market and enterprise: hidden list prices are normal. Ask only for a visible entry point or a plain explanation of how pricing works (per seat, per usage, platform fee). Its absence is a P3 finding unless it blocks a play.
- At every stage, prices or terms that differ between the site, the store, resellers and sales are a finding.
- For self-serve purchases, account creation should come after payment, not before.

**Common failures**
- "Book a demo" as the only offer.
- Gated content as the main early-stage offer, scored on form fills.
- Free trial with no route from high-fit signups to a human.
- Offers that require the buyer to do work before getting value.
- Prices or terms that differ between the site, the store and sales.

---

## 5. Motion and channels: how the offer reaches the audience

**Question:** Given layers 1 to 4, which motions should carry the offer to the ICP, and are the current ones doing that?

Choose channels last. A channel is justified only by the audience it reaches and the offer it carries.

**Outside-in checks**
- What the company actually runs: paid search and paid social (`~~SEO tool` paid research, ad libraries), organic search footprint, partner and marketplace listings, events, community and founder presence, visible outbound signals (SDR job posts, sequences shared by the user).
- Whether each motion targets the ICP and carries a fitting offer, or buys volume.
- Speed and route of response: what happens after a buyer raises a hand (public SLAs, chat, calendar booking on the page).
- For hybrid companies: whether self-serve and enterprise teams compete for the same accounts or branded search terms.

**Inside-out checks (if supplied)**
- Time to first human response by segment.
- MQL to SQL conversion and whether MQLs are worked at all.
- Pipeline by source, with source definitions stated.

**Patterns this method favors**
- Signal-based outbound to a named-account list, with the reason for each account visible to the rep.
- Speed-to-first-human-response SLAs tiered by segment.
- Routing low-ACV buyers to self-serve and high-fit self-serve buyers to sales.
- Founder-led content and teardowns at seed to Series A, measured on meetings.

**Patterns this method discounts**
- Generic cold lists, and AI that sends more generic email.
- Paid programs optimized for the cheapest form fill.
- Event booths with no meetings booked in advance.
- A/B tests and landing-page tweaks presented as a growth strategy.
- Adding a new motion before the weakest existing one is fixed.

---

## 6. Measurement: can the pipeline effect be seen

**Question:** If an experiment worked, would the company be able to tell?

**Outside-in checks**
- Analytics and tag presence on key pages (tag manager, analytics, CRM forms) via page source.
- Cross-domain journeys (site to store to app) that would break attribution.

**Inside-out checks (if supplied)**
- Definitions of sourced vs influenced pipeline, and whether they have changed.
- A permanent first-touch stamp on contacts and accounts.
- Stage definitions with entry and exit criteria; phantom or stale opportunities.
- Organic and AI-referral traffic visible in the CRM.

**Common failures**
- Deal-source logic changed mid-year; trends are not comparable.
- No first-touch capture; every source fight is opinion.
- Dashboards built before definitions.

**Rule:** if measurement scores 0 or 1, the first priority in the plan is a measurement fix, and no lift may be claimed until it ships.

---

## Public signals that stand in for private data

Most users run this plugin with a company website and nothing else. Before marking a check `needs data`, look for a public signal that answers part of it. Name the signal and its limits in the finding.

| Question | Public signal |
|---|---|
| Who actually buys | Case studies, review-site reviewer profiles (size, industry, role), customer logos enriched with `~~enrichment` or, without it, the employee ranges shown on LinkedIn company pages and Crunchbase, integration marketplace listings and their user counts |
| Which motion runs and how hard | Job posts (SDR, AE, ABM, partner, PLG growth roles and how many), territory or segment language in the posts |
| What the measurement stack can see | Page source: tag manager, analytics, ad pixels, marketing automation, form provider, hidden form fields, intent or visitor identification scripts |
| Where buyers meet the product | Reseller, marketplace and partner listings; who ranks for the buying queries |
| Situational triggers | Public deadlines and regulations in the category, funding and leadership news, technology end-of-life notices |
| Category-specific footprints | Public records that show an account's use of the category. Examples include certificate transparency logs for security and certificates, DNS and MX records for email and infrastructure, public GitHub activity for developer tools, app store listings for mobile |

A public signal is `observed` for what it shows and `inferred` for what it implies about the account. Never present it as the company's internal data.

**What changed in the last 12 months.** A single snapshot cannot show direction. Where a web archive is reachable, compare the current front page, main product page and pricing page with versions from about 6 and 12 months ago: positioning line, named segments, calls to action, pricing. Add dated press releases, leadership changes and the change in open go-to-market roles. Report what moved and when; a recent change explains lag on third-party surfaces and tells the reader which findings the company may already be working on.

**When enrichment is unavailable.** Profile 10 to 20 named customers from public pages instead: each customer's own site and about page for industry and region, careers pages or public filings for a size band, and case-study text for the role that bought. Record the source for each field, label the result `inferred`, and state how many customers could be profiled.

## Supplied data

CRM, analytics or ad exports, sales decks and earlier audits are optional. Use them only when the user provides them in this run. Label every finding that depends on them `supplied`, keep their numbers out of any public output, and make sure the report still stands on public evidence if they are removed.

### Reading CRM exports

Which reports to ask for, with fields and filters, is in crm-reports.md. Hand that list to the user when they offer CRM data.

Profile the exports first, with the optional CRM profiler if the user has it, or by working through the checks below yourself. The profile gives the inventory, the reconciliation between files, outcomes by quarter, the definition break and analysis window, the standard cuts with counts and intervals, the loss mix, buyer-role and stage tables, and open pipeline. Use its tables as the source for `supplied` findings, add further cuts only inside its window, and keep its output with the run's notes. Leave out teams outside the audit's scope, and use the start date sales operations gives if it marks a change in practice better than the data does.

A CRM profiler may cover the checks below. Read them anyway: they say what each table is for and what to do when a check fails. A rate that skips them is not ready for a finding.

1. **Check the exports against each other.** Count records, join on the opportunity ID, and compare totals (won count, won value) across exports. Exports usually carry different filters. Never combine figures from two exports in one comparison unless their totals reconcile, or state the difference next to the comparison.
2. **Read each report's filters before calling a field or record set a problem.** Before saying records should leave a denominator, check whether the report already excludes them. Before saying two fields disagree, test whether a third field explains the difference (for example, a source bucket that changes when a BDR-transfer flag is set). Report only the residue the rule does not explain.
3. **Find definition breaks, then use one window.** Tabulate closed outcomes (won, lost, cancelled or no-decision) by quarter. If the share of any outcome jumps or collapses, the definition or the practice changed. Pick the longest run of quarters on one definition, compute every win rate, segment cut, source cut and correlation inside that window only, and state the window in the finding. Blended rates across a break favor segments with more history on the looser definition. Name the break as a measurement finding, but do not let it block analysis when a clean window exists.
4. **Split by team or motion before any ICP claim.** Exports named for one motion often include others (SMB, public sector, renewals or channel owner roles inside an "enterprise" report). Cut win rate, deal size and volume by owner team or role first. State which teams the ICP and play findings cover, and exclude teams outside the audit's scope.
5. **Test confounds in contact-role and partner analysis.** Partner, internal and placeholder roles (partner account manager, contact primary) inflate role counts on partner deals. Count buyer roles only, and repeat the role comparison within partner-involved and non-partner deals. Report a correlation as a correlation.
6. **Look at the trend before the rates.** Report won count and won value by quarter. A large change in volume needs an explanation (headcount, scope or territory change, or real lift) before any play claims a lift.
7. **Read the loss mix inside the window.** Separate disqualifications and duplicates from real losses, and report the share of no-decision losses (unresponsive, delayed, deprioritized) next to pricing, feature and competitor losses.
8. **Check stage claims against the window too.** Clean-ups and mass cancellations distort exit-stage counts. Compute which stage deals leave from using real losses inside the window, not all closes.
9. **Show counts and respect the minimum.** Every rate carries its counts. A cut marked `low n`, or whose interval overlaps the window rate, is `directional` and does not carry a segment choice (scoring.md, "Rates and counts").
10. **Size the findings.** For each `supplied` finding, state the number of deals and the value it touches inside the window.
11. **Check what already runs.** Read campaign names, lead sources and partner fields for programs already aimed at the segment a play would target.

## Layer scores

Score each layer against the anchors below. The score must follow from the findings in that layer, not from upstream layers. Upstream gating changes the order of priorities, not the score.

| Score | Meaning | Test |
|---|---|---|
| 0 | Missing or broken. Downstream work on this basis will fail. | A P1 finding shows the layer does not exist or cannot work (no stated buyer at all; a form that cannot record its source; no offer short of buying). |
| 1 | Present but contradicted. | At least one P1 finding shows the layer exists but the evidence contradicts it (stated ICP differs from who buys; owned story current but most third-party surfaces old). |
| 2 | Sound with specific gaps. | No P1 finding in the layer; one or more P2 findings. |
| 3 | Strong. Use as a base for plays. | Only P3 findings or none, and at least one observed strength cited. |

Two cases come up often. Neither is P1 by default; each has to be earned from this company's evidence.
- **ICP too broad to list.** A stated ICP that no one could build an account list from ("revenue teams", "companies big and small"). It is P1 only when there is also evidence that the breadth costs pipeline: customers or wins that cluster in a narrower set than the stated ICP, outbound or ads aimed at the broad set, or segment win rates that differ. A broad front page line with a tight segment visible in case studies, job posts and campaigns is P2 or P3.
- **Offers with a missing middle.** Plenty of content at the top, then only "book a demo". It is P1 only when the search for a middle offer was thorough (site, resource library, ads, partner pages, product tours, calculators, community) and came up empty, and the motion needs one (layer 4 table). A self-serve trial, tour or diagnostic that exists but is hard to find is a different finding.

When both of these are the top findings, check the other four layers again before naming them the constraint, and say in the summary what evidence would have pointed elsewhere.

A layer with no P1 finding cannot score below 2. If every layer scores 1, re-check the severity of each P1 before delivering. Each score cites the findings that justify it.
