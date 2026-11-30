# Executive Briefing, Visual Intelligence & Strategic Communication
## Phase 1 — Public reference research and preliminary design requirements

**Research date:** 2026-11-29 · **Revision:** 0.1 · **Disposition:** Initial research tranche delivered; phase closure pending · **Scope:** Research only; no final skill implemented.

## 1. Executive summary

**Recommendation:** Develop an evidence-aware briefing pipeline, not a general summarization prompt or dashboard generator. Use a shared, traceable content representation and a small family of original editorial layouts. The primary product is a one-page end-of-session progress brief that states what changed, what was demonstrated, what is still uncertain, why it matters and what to do next.

The public materials inspected suggest three complementary design traditions: consulting reports prioritize the governing message; scientific and oversight briefs preserve method, evidence and qualifications; engineering updates distinguish observed outcomes from planned mitigation. Financial fact sheets contribute disciplined numeric comparisons and as-of dates. No inspected skill demonstrated the complete combination of these capabilities with independent semantic and rendered-document QA.

**Research coverage:** 16 PDF documents visually inspected (23 rendered page views, including introductory/reference pages); three additional PDFs opened but visual access failed. Additional HTML reports, templates, practices, skill instructions, standards and rendering documentation were investigated. The initial target of 30–50 substantive document examples has not been met to the requested depth: repeated house styles, landing pages and instructional documents are not equivalent to independent, fully inspected report examples. The reference collection below is an initial curated tranche, not a completed visual corpus.

**Key decisions (proposed):**

- Default to answer-first editorial progress reporting; use a dedicated decision memo only when an actual decision is at stake.
- Track artifact state, execution state, evidence state and delivery state separately; a single status badge is inadequate.
- Enforce critical factual and disclosure gates before rendering. Preserve unresolved blockers in the one-pager.
- Prefer a narrow, one-column reading path with optional parallel evidence sections over a grid of decorative cards.
- Start with Markdown plus a deterministic HTML/CSS-to-PDF candidate; compare with ReportLab and Typst before locking a renderer.
- Make comprehension, factual fidelity and layout integrity measured outcomes, not promises.

## 2. Research methodology

The investigation used broad topic searches, domain-focused searches of publishers, PDF discovery, direct document opening, rendered-page inspection, repository discovery, direct retrieval of raw SKILL.md and referenced templates, and standards/documentation searches. Evidence was recorded at source level. Where multiple issues of the same publication were opened, they were kept separate but treated as a single design family for diversity assessment. Research was qualitative, purposive and non-exhaustive; no systematic review or quantitative usability experiment was performed.

Evidence labels used here: **VERIFIED** = directly observed document or instruction content, not independent confirmation of its claims; **DOCUMENTED** = a source describes the practice; **INFERRED** = interpretation of observed patterns; **PROPOSED** = design requirement awaiting evaluation; **UNVERIFIED** = insufficient evidence; **BLOCKED** = an attempted access or validation failed. No claim is EXPERIMENTALLY VALIDATED in this tranche.

Inspection levels: V = PDF page visually examined and text access available; T = source text inspected but visual access unavailable/not performed; L = landing page or limited metadata only. Page numbers in the register are 1-based PDF indices, with printed page numbers in parentheses where established. All references were retrieved on the research date above; changing URLs may serve a different edition later. Exact page box dimensions, font families, font point sizes and color hex values were not measured. Orientation, color and density are qualitative observations of rendered pages. Density: low, moderate or high relative to the inspected page, not a computed word count.

## 3. Search coverage and boundaries

| Domain | Evidence acquired | Remaining coverage |
|---|---|---|
| Strategy consulting | McKinsey, Bain, BCG, Strategy&, Oliver Wyman visual PDFs | Kearney, Roland Berger, L.E.K., EY-Parthenon, Monitor Deloitte |
| Professional services | Deloitte and Accenture visual PDFs and web reports | PwC independent of Strategy&, EY, KPMG, IBM, Capgemini |
| Engineering | GitHub recurring incident reports, GitLab reporting practice, OpenAI system-card access attempt | Actual internal-style project update, ADR, PR/FAQ and decision memo exemplars; Google, Microsoft, Meta, Stripe, Netflix, other organizations |
| Scientific and oversight | GAO highlights, OECD note, Carsey policy brief HTML, World Bank series | Scientific graphical abstracts, NIST, UN, IMF, peer-reviewed design/reading studies |
| Financial | iShares and Vanguard fact sheets; J.P. Morgan guide landing | Tear sheets with explicit investment decisions, risk scenarios and analyst recommendations |
| Project dashboards | Smartsheet template; NASA project profiles and Alexandria status report text; NISTA landing | Fully inspected real dashboard, responsive/print comparison, portfolio decisions |
| Editorial/data visualization | Selected methodology and standards sources | Actual FT, Economist, Reuters, Bloomberg, OWID editorial exhibits; verified typography sources |
| Skills and rendering | Anthropic, Atlassian instructions, Agent Skills spec, five renderer/QA documentation sources | Broad GitHub/GitLab/Hugging Face discovery, checkout, commit-pinned review, dependency/license/security audits and experiments |

Search patterns included combinations of publisher names with `executive summary`, `at a glance`, `key takeaways`, `filetype:pdf`, `one page project status report`, `research brief`, `fund fact sheet`, `engineering weekly update`, `availability report`, `major project dashboard`, `SKILL.md`, and `generate-status-report`. This is a thematic description, not an exhaustive verbatim query log. No fabricated search logs, source counts or inspection claims are included.

## 4. Consulting report reference library

The following register provides specific page-level observations. Dates marked circa or edition are approximate. Intended audience and reusable principle are analytical interpretations, not publisher claims unless clearly stated.

| ID / publication / source | Pages and inspection | Observed visual and information pattern | Transferable principle / limitation |
|---|---|---|---|
| C01 McKinsey Global Institute, [The next big arenas of competition — executive summary](https://www.mckinsey.com/~/media/mckinsey/mckinsey%20global%20institute/our%20research/the%20next%20big%20arenas%20of%20competition/the-next-big-arenas-of-competition-executive-summary-final.pdf), Oct 2024 | V; PDF 5,10 (3,8) | Portrait; oversized serif section heading at left, offset list of five findings, bold opening phrases, generous whitespace. Exhibit uses direct labels and time/units/source context. Moderate–high density. | Use a conclusion and short bold lead-ins; preserve chart units. Large offset margins and complex bubble exhibits would consume too much of a daily card. No clear next-action contract. |
| C02 Bain, [Integrating Due Diligence to Build Lasting Value](https://www.bain.com/contentassets/471f0047d66148a7ae93bcdf80e8468a/bain_brief_integrating_due_diligence_to_build_lasting_value_2.pdf), circa 2019 | V; PDF 3 (1) | Portrait; compact at-a-glance summary of three bullets, restrained red accents and rules; detailed serif prose below. Moderate–high density. | Separate executive takeaways from detail; keep a consistent visual boundary. Lower-page narrative is too dense for fast task resumption. |
| C03 Bain, [How Will Financial Services Private Equity Investments Fare in the Next Recession?](https://www.bain.com/contentassets/3d5654270c824059b589d2755a27e012/bain_brief_how_will_financial_services_pe_investments_fare.pdf), 2019 | V; PDF 3 (1) | Portrait; four concise summary bullets, risk and implications ahead of narrative; same house style as C02. | Combine risk and consequence in the summary; don't mistake three Bain examples for three independent layout innovations. |
| C04 Bain, [Beyond the Downturn: Recession Strategies to Take the Lead](https://www.bain.com/contentassets/f97a479571d04408ab8c8d20f150d6ca/bain_brief_beyond_the_downturn_recession_strategies_to_take_the_lead.pdf), circa 2019 | V; PDF 3 (1) | Portrait; four key points above detailed prose; strategic choices under uncertainty. | Scenario uncertainty can remain alongside recommendations. Avoid copying house color or brand. |
| C05 BCG, [CEO’s Guide to Maximizing Value from AI in 2024](https://media-publications.bcg.com/BCG-Executive-Perspectives-CEOs-Guide-to-Maximizing-Value-from-AI-EP0-3July2024.pdf), July 2024 | V; PDF 2,3 (summary printed 2) | Landscape presentation; dark heading area, three colored takeaway labels aligned with supporting explanations, strong left-to-right correspondence. Moderate–high density. | Pair each claim with its evidence; reuse alignment rather than saturated emphasis. Slide-sized text and dense evidence do not translate unchanged to portrait. |
| C06 Deloitte, [Bridging the Certainty Gap — APEC CEO Survey, Latin America](https://www.deloitte.com/content/dam/assets-shared/docs/about/2025/latin-america-report-deloitte-apec-ceo-survey-2025.pdf), 2025 | V; PDF 3 (02) | Landscape; dark blue background, green kicker, italic thesis, two narrow columns of prose, decorative map and section navigation. High prose density. | Use a thesis followed by grouped evidence and clear section navigation in longer documents. Decorative space and reversed text are unsuitable as daily defaults. |
| C07 Accenture, [From early impact to enduring advantage](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy26/q3/Accenture-Impact-to-advantage.pdf), FY2026 | V; PDF 3,5 (p3 author/context) | Portrait; numbered claim heading, purple number, prominent serif callout, indented narrative and examples. Moderate density; substantial white space. | Strong claim-led section sequencing; remove repeated headlines and callouts when they say the same thing. |
| C08 Strategy&, [eReadiness 2024](https://www.strategyand.pwc.com/it/en/assets/pdf/ereadiness-study-2024.pdf), Sep 2024 | V; PDF 3–4 | Landscape; photo-led agenda followed by key-insight layout with left context rail, rules, bolded phrases and visible survey context. Moderate–high density. | Attach survey scope and distinguish reported intention from realized behavior; remove photography and excessive side rails in progress briefs. |
| C09 Oliver Wyman, [Global Fleet and MRO Market Forecast 2025–2035 — executive summary](https://arsa.org/wp-content/uploads/2025/03/ARSA-OW-2025FleetAndMROMarketReport-ExecSum-03162025.pdf), 2025, hosted by ARSA | V; PDF 4–7 | Portrait report; p7 condensed uppercase header, chronological and comparative text, historical versus forecast periods. High prose density. | Explicitly label observed and projected values. Avoid long uppercase headers and dense paragraphs. |

Additional consulting HTML references (T/L, not counted as visually inspected PDFs): BCG [From Potential to Profit with GenAI](https://www.bcg.com/publications/2024/from-potential-to-profit-with-genai), Jan 12 2024 (T): contrast projected value with realized results and disclose survey basis. Oliver Wyman [2025 Global Performance Transformation](https://www.oliverwyman.com/our-expertise/insights/2025/apr/global-performance-transformation-report.html), Apr 2025 (L/T limited web summary): communicate respondent scope. Deloitte [State of AI in the Enterprise 2026](https://www.deloitte.com/global/en/what-we-do/capabilities/ai/research/state-of-ai-in-the-enterprise-2026.html), 2026 (T): findings organized with actions and survey context. Accenture [Pulse of Change](https://www.accenture.com/en/insights/pulse-of-change), Oct 19 2026 edition observed (T): explicit date, reading-time estimate, section navigation and survey segmentation. These are useful secondary communication references, not independently audited full reports.

## 5. Actual public one-page report examples

| ID | Source and inspection | Why it matters | Limitations |
|---|---|---|---|
| P01 | GAO [AI Acquisitions: Agencies Should Collect and Apply Lessons Learned to Improve Future Procurements](https://www.gao.gov/assets/gao-26-107859-highlights.pdf), Apr 2026, V PDF 1 | Standalone highlights page with finding-first title, large findings column, comparison table and smaller rationale/recommendation column. Portrait, blue rules, high density. Excellent functional reference for evidence and accountability. | Smaller sidebar text, report-specific terminology and table density are not ideal for 30-second reading. |
| P02 | GAO [Artificial Intelligence: Generative AI’s Environmental and Human Effects](https://www.gao.gov/assets/gao-25-107172-highlights.pdf), Apr 2025, V PDF 1 | Portrait; rationale sidebar, key findings with qualifications, categorical risk diagram. High density. | Visual categories need explanation; diagram should not be read as magnitude. |
| P03 | Smartsheet [One-Page Project Status Report Template](https://www.smartsheet.com/sites/default/files/2025-05/IC-One-Page-Project-Status-Report-Template-10776_PDF_0.pdf), 2025 path, V PDF 1 (second page contains disclaimer) | Portrait; blue-gray table scaffolding, project metadata, status and risk fields. Low actual content density (blank). Useful field inventory. | Blank template, not evidence of real project reporting quality; excessive gridlines, no prominent single next step. |
| P04 | GAO [AI: Agencies Have Begun Implementation but Need to Complete Key Requirements](https://www.gao.gov/assets/gao-24-105980-highlights.pdf), Dec 2023, V PDF 1 | Portrait; rationale rail, findings and quantitative bar chart. | Highlights extend beyond one page; chart axis treatment warrants care. Use an honest full-scale comparison. |
| P05 | GAO [AI: Federal Efforts Guided by Requirements and Advisory Groups](https://www.gao.gov/assets/gao-25-107933-highlights.pdf), Sep 2025, V PDF 1 | Portrait; dense table of institutional roles and a methodology/rationale rail. Strong scope and responsibility separation. | Heavy for daily reporting; useful only when roles or dependencies need to be compared. |

Financial fact sheets F01–F02 below are also genuine compact reporting pages. The inspected consulting pages are executive-summary pages embedded within longer documents; do not conflate them with standalone one-page progress reports. GAO P01 is the strongest inspected evidence-oriented standalone analog, while P03 is the closest blank project-status layout.

## 6. Engineering progress report examples

- GitHub [October 2026 availability report](https://github.blog/news-insights/company-news/github-availability-report-october-2026/) (T): incident-level narrative with impact, remediation and continuing work. Transfer: separate restoration from longer-term corrective action.
- GitHub [September 2026 availability report](https://github.blog/news-insights/company-news/github-availability-report-september-2026/) (T): time-bounded impact and changes, with follow-up. Transfer: timestamp observations and distinguish incident evidence from intended improvements.
- GitHub [July 2026 availability report](https://github.blog/news-insights/company-news/github-availability-report-july-2026/) (T): dependencies and remediation provide a template for explaining technical consequences, not merely listing tasks.
- GitLab [AI Coding asynchronous updates](https://handbook.gitlab.com/handbook/engineering/ai/ai-coding/how-we-work/async-updates/) (T, process documentation): explicitly structured updates on progress/status, next steps and blockers, with links to supporting context. This is a directly relevant practice but not a real completed engineering report.
- OpenAI [GPT-4.5 System Card](https://cdn.openai.com/gpt-4-5-system-card.pdf), 2025: PDF text access attempted and partial content retrieved; screenshot failed. No visual or evaluation-methodology conclusions drawn here.

**Engineering design requirement (INFERRED):** A report must not collapse code implementation, test execution, deployment and operating verification into “done.” Incident-style reporting also suggests a separate issue-impact-remediation structure when relevant. For end-of-session use, include a specific resume point (artifact, command/query, dependency or decision), not an invented commitment.

## 7. Scientific and policy research brief examples

- OECD [PISA 2022 results — Mexico country note](https://www.oecd.org/en/publications/pisa-2022-results-volume-i-and-ii-country-notes_ed6fbcc5-en/mexico_519eaf88-en.html), Dec 5 2023 (T): comparative outcome reporting and explicit data quality context. Transfer: keep sample/population and reliability qualifications next to conclusions.
- University of New Hampshire Carsey School [U.S. Births Hit a 43-Year Low](https://carsey.unh.edu/publication/us-births-hit-43-year-low), Apr 30 2024 (T): policy research snapshot with one main finding; downloadable PDF access failed (403). HTML/publisher description is not a visual inspection. Apparent metadata/text inconsistencies were not resolved, so no specific statistics are reused.
- Carsey [Writing for the Carsey School of Public Policy](https://carsey.unh.edu/writing-carsey-school-public-policy) (T, guidance rather than report): proposes a compact research snapshot of roughly 200 words focused on a finding and figure. Supports testing our word budget, but not proof of reading speed.
- World Bank [Policy Indicators Briefs](https://www.worldbank.org/en/about/unit/unit-dec/policy-indicators-group/policy-indicators-briefs) (L): candidate series; individual briefs not visually inspected.
- GAO P01–P05 demonstrate communicating scope, uncertainty and evidence limitations. They are public oversight reports, not peer-reviewed scientific papers.

**Scientific requirements:** State hypothesis versus result; design versus execution; units and population; comparator; uncertainty where available; limitations of observational attribution; effect versus significance; and the decision criterion. Preserve negative or null results. Never imply an unexecuted experiment or planned analysis generated evidence.

## 8. Financial and investment reporting examples

| ID | Reference | Visual/structural findings | Transfer and caution |
|---|---|---|---|
| F01 | iShares [Core S&P 500 ETF (IVV) fact sheet](https://www.ishares.com/us/literature/fact-sheet/ivv-ishares-core-s-p-500-etf-fund-fact-sheet-en-us.pdf?source=content_type%3Areact%7Cfirst_level_url%3Aarticle%7Csection%3Amain_content%7Cbutton%3Abody_link), V PDF 1 | Portrait, asymmetric two columns; larger performance chart/table region, smaller quick facts and fees; numeric dates and qualifications. High density. | Explicit as-of dates, numeric alignment, comparator and units. Dynamic URL returned inconsistent edition dates in text and image (March versus June 2026); no numbers or current-edition claims carried forward. |
| F02 | Vanguard [Total Stock Market ETF (VTI) fact sheet](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F0970.pdf), Sep 30 2026 edition observed, V PDF 1 | Portrait; comparative return table, style graphic, quick facts sidebar, numerous footnotes. High density. | Benchmark clarity, date, units and neatly aligned numbers; move nonessential qualifiers to appendix while preserving material caveats. |
| F03 | J.P. Morgan [Guide to the Markets](https://am.jpmorgan.com/us/en/asset-management/adv/insights/market-insights/guide-to-the-markets/), L | Landing/FAQ describes chart collection, update cadence and sources. No actual slide inspected. | Candidate for future exhibit study; publisher terms restrict modification/rebranding. No template copying. |

Investment fact sheets are recurring evidence snapshots, not progress cards. Their numeric discipline is reusable; their density, investment-specific warnings and marketing treatment are not defaults for engineering communication.

## 9. Executive dashboard and project portfolio reporting examples

| ID | Source | Inspection result and lesson |
|---|---|---|
| D01 | GAO [NASA: Assessments of Major Projects](https://files.gao.gov/assets/gao-26-108556.pdf), 2026 | T; Appendix I printed pp. 39–40 inspected in text. Standardized project profiles, cost/schedule performance, timelines, challenges and project office comments. Screenshot failed (unsupported content type). Reuse baseline versus current state and explicit source viewpoint; no visual claims. |
| D02 | City of Alexandria [FY25 Q4 Quarterly Capital Project Status Report](https://media.alexandriava.gov/content/budget/FY25Q4QuarterlyCapitalProjectStatusReportFinal.pdf), period through June 30 2025 | T; report overview and executive summary examined. Screenshot failed due to file size. Complexity classification is not a performance or health assessment; keep them separate. |
| D03 | UK Government [Progress report on the Government Major Projects Evaluation Review action plan](https://www.gov.uk/government/publications/progress-report-on-the-government-major-projects-evaluation-review-action-plan/progress-report-on-the-government-major-projects-evaluation-review-action-plan-html), May 1 2026 | T; separates achievements and outstanding actions. Useful accountability/commitment structure. |
| D04 | NISTA [Annual report 2024–2025](https://www.gov.uk/government/publications/nista-annual-report-2024-2025), Aug 11 2025 | L; public landing examined. Linked dashboard returned no readable content; actual layout and interactions UNVERIFIED. |
| D05 | Smartsheet P03 | V; blank template, not a live portfolio dashboard. |

For a portfolio report, show three to five decision-relevant initiatives rather than attempting to reproduce a full PMO dashboard. Proposed columns: initiative, verified change, constraint, next milestone. A health indicator requires stated criteria; where insufficient evidence, explicitly state unknown. A dashboard visual reference remains a material research gap.

## 10. Public PDF inventory and inspection audit

The PDF register is intentionally cross-referenced rather than duplicating all descriptive fields. The 16 successful PDF sources: C01–C09 (9), P01–P05 (5), F01–F02 (2). Three additional PDF access attempts are recorded in §6 and §9: OpenAI system card, D01 and D02. Their visual findings are not counted. The Carsey PDF returned HTTP 403 and is not counted as an opened PDF. The source links in §§4–9 identify the original artifacts; no copyrighted screenshots or templates are redistributed.

| Visual family | Distinct inspected PDFs | Rendered page views |
|---|---:|---:|
| Consulting | 9 | 16 |
| Project template and oversight highlights | 5 | 5 |
| Financial fact sheets | 2 | 2 |
| Total | 16 | 23 |

The page-view count includes introductory pages and repeated layout families. It does not mean 23 distinct standalone one-page reports. No exact font metrics, physical page sizes or reproducible screenshot archives are available in this tranche. To reproduce, follow the URL and inspect the recorded page(s); dynamic PDFs may require edition archiving in a future authorized evidence register.

## 11. Annotated visual inspection synthesis

| Observation (VERIFIED at cited pages) | Interpretation (INFERRED) | Candidate requirement (PROPOSED) |
|---|---|---|
| C01 p5 and C02–C04 p3 use summary blocks before detailed text | Primary message has an obvious entry point | A single action/observation headline; secondary content follows |
| C05 p3 aligns takeaway labels with evidence | Claim-evidence pairing improves navigability as a design hypothesis | Every consequential claim has adjacent evidence or explicit reference |
| P01 p1 groups rationale/recommendations separately from findings | Readers can locate context, evidence and action by distinct labels | Preserve separate risk and next-action zones |
| C08 p4 and F01/F02 p1 supply contextual survey/time/comparison details | A number is not interpretable without denominator, units and date | Use an evidence capsule; avoid isolated KPI tiles |
| C06 p3 uses decorative map and dark panel | Branding/decor can take space from the working message | No decorative visuals on default brief |
| P03 p1 uses many fixed form cells | Rigid forms may fail on sparse or dense source content | Use adaptive sections and omit empty optional blocks |
| P02 p1 uses categorical diagram | Categorical relationships need not be numeric | Only use a diagram when it answers a real question |

None of these observations demonstrates faster reading or lower cognitive effort experimentally. Original prototypes need controlled evaluation.

## 12. Layout pattern analysis

Six recurring patterns emerge: (a) answer-first list, (b) claim plus evidence rows, (c) contextual sidebar plus findings, (d) quantitative fact sheet, (e) status matrix and (f) incident narrative. Their suitability depends on purpose. A daily card benefits from (a)+(b); a research brief from (b)+(c); a portfolio from (e); a KPI-driven brief from (d); a blocker report from (f).

Use one dominant reading order. Parallel columns are appropriate only where content is genuinely parallel; never force a reader to shuttle between several disconnected cards. Avoid converting a multipage consulting slide deck into a tiny replica. Layout density must reflect task complexity and amount of verified evidence, not fill available space.

## 13. Information hierarchy

Proposed hierarchy: 1) reporting scope and date; 2) governing conclusion; 3) up to three meaningful changes or outcomes, with evidence; 4) material caveat or blocker and its impact; 5) next action or decision; 6) compact references. The conclusion should be readable independently of the detail. Use a short context sentence only if it changes interpretation. If no baseline exists, explicitly report current known state, not an invented delta.

A decision brief should lead with the decision and recommendation. A research brief should lead with the evidence-supported result or lack of a result. A progress brief should lead with what changed. A portfolio brief should lead with the cross-project priority or material risk. For routine updates without decision or risk, do not manufacture either.

## 14. Typography and editorial design

Observed sources use purposeful type contrast, consistent alignment, white space and bold lead-ins (C01–C05, F01–F02). Font family and point sizes were not measured. Proposed original defaults for prototyping: a licensed sans-serif family (Inter, Source Sans 3 or Noto Sans to be verified); sentence-case headings; restrained weights; tabular numerals; a left-aligned reading path; white background and near-black body type. Avoid using all-caps beyond small metadata.

Initial design tokens (NOT validated): Letter and A4 portrait; 16–20 mm margins; 10.5–12 pt body; 18–24 pt conclusion; 9–10 pt source note; 1.25–1.4 body line-height; 4 pt spacing base. These are candidates for real layout, print and screen testing, not accessibility guarantees. Body type must never be automatically shrunk below the chosen tested floor. Brand-neutral accent proposed: muted deep teal; semantic blockers shown by labels and text, not only color. Evaluate alternative typefaces, Spanish accents, long technical IDs and line breaks. Font licensing and embedded-glyph coverage remain pending.

## 15. Data visualization findings

The empirical graphical-perception literature provides relevant grounding: Cleveland and McGill, [Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods](https://doi.org/10.1080/01621459.1984.10478080), 1984 (bibliographic/abstract inspection, not replication). Prefer common-scale position or length for precise comparison rather than area or angle when appropriate. See also the [IBCS Version 2.0](https://www.ibcs.com/ibcs-version-2-0/) source (documentation examined; no compliance or certification claim). FT Visual Vocabulary was located but the opened content was not readable in the research environment; it remains an uninspected candidate.

| Question | Preferred candidate | Required context |
|---|---|---|
| Did a metric change? | Before/after values or small dot/bar comparison | Units, periods, comparator, uncertainty |
| Is the metric stable? | Line chart if sufficient ordered observations exist | Time scale, gaps and consistent definitions |
| Which project needs attention? | Status matrix with text labels | Explicit criteria, dependency impact |
| How strong is the evidence? | Text status + evidence source | What was actually inspected/executed |
| What is the next milestone? | Text or simple sequence | Approved versus proposed, no fake dates |

No chart by default. No synthetic KPI, invented trend, ungrounded percentage complete or visual encoding of ordinal evidence as a precise numeric score. Raw percentages must retain denominator and reference window where material. Charts need accessible text alternatives and must not silently omit uncertainty. Chart source and transformation must be recorded.

## 16. Communication methodology comparison

The [Minto Pyramid Principle concept](https://www.barbaraminto.com/concept) and [textbook information](https://www.barbaraminto.com/textbook) were inspected. They document hierarchical grouping and the situation/complication/question framing. The source provides a communication methodology, not an experimental comparison for our target population. No proprietary materials were acquired.

| Method | Appropriate use | Misuse to avoid | Research status |
|---|---|---|---|
| Pyramid Principle | Answer first; logically grouped support | Making a hypothesis sound like a conclusion | Documented, direct source |
| SCQ/SCQA | Establish context and frame a non-obvious question | Repeating setup in every recurring update | Documented concept; application proposed |
| BLUF | Routine updates, blockers, urgent decisions | Omitting important supporting caveats | Candidate; dedicated source review pending |
| What / So what / Now what | Progress, implications, next steps | Forcing a business outcome when none is measured | Candidate |
| 3P (progress, plans, problems) | Weekly and asynchronous engineering updates | Treating planned work as an accomplishment | Direct skill instructions inspected; §18 |
| MECE | Scope decomposition or alternatives | Forced disjoint categories that distort dependencies | Candidate; deeper review pending |
| A3 | Complex problem-solving, root cause and countermeasure reasoning | Squeezing a detailed A3 into a daily card | Candidate |
| ADR / decision memo | Trade-offs and approved architecture choices | Inventing ownership or approval | Candidate |
| RAID / management by exception | Risk, assumptions, issues and dependencies | Turning all reporting into issue lists | Candidate |
| Inverted pyramid | Short executive updates and news | Removing low-frequency but critical caveats | Candidate |
| SBAR | Concise situation and recommendation | Importing clinical semantics into unrelated work | Candidate |

Proposed routing: use BLUF plus What/So what/Now what as a lightweight editorial default; use 3P when the recipient explicitly expects a recurring update; use pyramid grouping for supporting evidence; use decision-memo format only for an actual choice; use a risk brief where unresolved constraints are the main event. Do not mechanically combine every method. Documented methodology does not establish superiority of our proposed combination.

## 17. Cognitive accessibility and ADHD-friendly design

The W3C Working Group Note [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) (2021) offers relevant guidance on clear structure, recognizable sections, clear language and helping readers find or resume tasks. It is informative guidance, not by itself a WCAG/PDF conformance standard. Nielsen Norman Group's [How Users Read on the Web](https://www.nngroup.com/articles/how-users-read-on-the-web/) and [Applying Writing Guidelines to Web Pages](https://www.nngroup.com/articles/applying-writing-guidelines-web-pages/) describe web-reading patterns and concise/scannable writing. These studies concern web use and should not be treated as direct evidence of PDF comprehension or ADHD-specific effects.

| Principle | Proposed application | Evaluation required |
|---|---|---|
| Visible structure | Consistent locations for outcome, caveat and next step | Time to find each element |
| Chunking | Three to five meaningful units rather than dense prose | Recall of main findings and material uncertainty |
| Recognition over recall | Include artifact names, concrete resume point and source links | Ability to resume a task without rereading full logs |
| Reduced extraneous load | Remove decorative graphics, duplicated headers and empty fields | Self-reported effort and comparative comprehension |
| Progressive disclosure | A one-page brief and optional technical appendix | Whether caveats survive compression |
| Accessible status | Text plus sufficient contrast; logical reading order | Grayscale, screen reader and contrast checks |

The skill must preserve technical depth, not equate cognitive accessibility with simplified reasoning. Use a brief, direct main message and keep methodological details accessible. Research on Sweller's cognitive load theory, Mayer's multimedia learning, Baddeley's working memory, task resumption and ADHD-specific executive functioning remains pending at primary-study depth. No clinical claim, measured cognitive-load reduction, or ADHD-specific benefit is established here. The 30–60 second goal is a target to evaluate under realistic conditions, not a label to place automatically on outputs.

## 18. Existing Agent Skills

### S01 — Anthropic internal-comms

Direct inspection: [SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/internal-comms/SKILL.md) and [3P updates reference](https://raw.githubusercontent.com/anthropics/skills/main/skills/internal-comms/examples/3p-updates.md), main branch, accessed 2026-11-29. No checkout, commit pin or execution performed. The skill routes communication types to examples; the 3P example explicitly targets compact updates that are readable in roughly 30–60 seconds. It guides synthesis of team communication into progress, plans and problems. This is the most directly relevant inspected instruction set for daily/weekly communications. The inspected text does not establish a structured evidence ledger, cross-source claim validation, multi-dimensional completion state, deterministic rendering or independent visual QA. Source selection based on apparent importance/activity should not substitute for relevance and evidence quality. Reuse the concept of routing and compact structure; do not copy instructions without license review.

### S02 — Atlassian generate-status-report

Direct inspection: [SKILL.md](https://raw.githubusercontent.com/atlassian/atlassian-mcp-server/main/skills/generate-status-report/SKILL.md) and [report templates](https://raw.githubusercontent.com/atlassian/atlassian-mcp-server/main/skills/generate-status-report/references/report-templates.md), main branch. The inspected materials define report scope, data gathering via Jira, work categorization and different reporting templates for audiences/cadences. Potential reuse: explicit reporting window, audience routing, source links and blocked work visibility. Gap: ticket counts do not establish project value or percentage complete; a Jira status is not necessarily proof that work was tested or deployed. Publishing is a separate permissioned operation and must not happen implicitly. No execution, auth testing, dependency review or license conclusion.

### S03 — Anthropic PDF skill

Direct inspection: [PDF SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/pdf/SKILL.md). The inspected instructions include programmatic PDF operations and library usage examples. They are useful as a low-level reference, not evidence of validated executive layout quality, semantic fidelity or accessible PDF generation. No scripts executed or evaluated.

### S04 — OpenAI skill catalog and broader discovery

The [openai/skills repository](https://github.com/openai/skills) was examined at catalog level. Individual candidate implementations were not audited in this tranche. Treat google/skills, wshobson/agents, obra/superpowers, K-Dense scientific-agent-skills, community executive-summary skills, GitLab, Hugging Face and platform-specific registries as a backlog, not as verified implementations or dependencies.

### S05 — Agent Skills specification

The public [Agent Skills specification](https://agentskills.io/specification) was opened. It documents a skill directory with `SKILL.md` YAML metadata and optional `scripts/`, `references/`, `assets/`, and a progressive-disclosure loading approach. This supports a small portable instruction core with references loaded as needed. It does not certify cross-agent behavioral consistency. Verify the current spec and validate package metadata before release; separately run installation and execution checks on each intended agent platform.

## 19. Existing report-generation implementations

The Atlassian report templates (S02), Anthropic PDF library examples (S03), Smartsheet status report template (P03), GitLab reporting procedure (§6), and renderer API documentation (§20) are practical reference components at different abstraction levels. They are not interchangeable: a template defines visual fields; an agent instruction defines how to gather/report data; a renderer converts structured input; a QA system tests the result.

No complete open-source report-generation pipeline has been checked out, installed and run in this phase. A subsequent implementation audit should inspect pinned source files, sample input/output, error handling, dependency manifests, test coverage, security issues, licenses and reproducible execution. Quarto, Pandoc, Paged.js, fpdf2, python-docx, browser print pipelines and Jinja2-based report repositories are candidates, not evaluated solutions.

## 20. Candidate rendering technologies

Documentation inspected directly: [WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/), [ReportLab](https://docs.reportlab.com/reportlab/userguide/ch1_intro/), [Typst](https://typst.app/docs/), [Playwright page.pdf](https://playwright.dev/docs/api/class-page#page-pdf), [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/). The matrix expresses engineering judgments from documented interfaces, not results of executed rendering tests.

| Candidate | Relevant documented capability | Expected trade-off / open question | Proposed role |
|---|---|---|---|
| WeasyPrint | HTML/CSS document rendering and paged media; Python interface | Native library setup, CSS support, font substitution and accessibility profiles require tests | Leading deterministic PDF candidate alongside HTML output |
| ReportLab | Programmatic PDF generation and layout primitives | Precise geometry but dual layout logic for HTML; flowables and line wrapping must be tested | Control/comparison renderer or geometry-critical fallback |
| Typst | Document typesetting, reusable templates, PDF output | New language/runtime; cross-format parity and accessible export need validation | High-quality alternative candidate |
| Playwright/Chromium | Browser print PDF API and CSS styling | Browser version, print defaults, fonts and browser sandbox; deterministic output not guaranteed | Responsive HTML and browser-based PDF comparison |
| PyMuPDF | PDF parsing, page render and content geometry | Licensing review, text ordering, glyph coverage and false-positive handling | QA candidate; not mandatory renderer |

WeasyPrint is documented as BSD-licensed; confirm exact release and transitive dependency licenses. Do not choose based solely on this table. Test the same structured brief with all three primary candidates: WeasyPrint, ReportLab and Typst. Chromium is a comparator when responsive HTML and print parity matter. Record environment, versions, actual page count, page dimensions, extraction accuracy, output size, latency, overflow behavior and visual defects. Reproduce with a pinned runtime and local fonts; no network resource fetching by default.

Markdown is the portable semantic baseline; HTML is an editable responsive view; PDF is the shareable archival view. DOCX, PNG, slides and Slack adapters should be added only after a shared content contract is stable. Keep output-specific constraints separate from content generation.

## 21. Evidence-based capability comparison

Legend: **D** = demonstrated by inspected instructions/reference structure (not runtime-tested); **P** = partially addressed; **NE** = not established by inspected material; **N/A** = outside scope. NE is not a claim that the capability cannot exist elsewhere in a repository.

| Capability | Anthropic internal-comms | Atlassian status-report | Anthropic PDF | Proposed system (target only) |
|---|---|---|---|---|
| Concise recurring updates | D | D | N/A | Required |
| Audience/format routing | D | D | N/A | Required |
| Source gathering and references | P | D | N/A | Required |
| Delta with baseline verification | P | P | N/A | Required |
| State taxonomy and evidence separation | NE | P | N/A | Required |
| Scientific uncertainty retention | NE | NE | N/A | Required |
| Machine-readable claim/evidence ledger | NE | NE | NE | Required |
| Structured semantic failure gates | NE | NE | NE | Required |
| Premium one-page visual design | NE | NE | P | Required |
| Rendered-page QA | NE | NE | NE | Required |
| Portable cross-agent effectiveness | NE | NE | NE | Evaluation required |

No numeric quality scores or empirical ranking are warranted. The strongest conceptual reuse is S01/S02 for routing and progress reporting, P01 for evidence-first one-page structure, and GitLab/GitHub for recurring state and incident accountability. Each capability must be tested independently; attractive output cannot compensate for a factual failure.

## 22. Identified gaps

**Critical gap: state truth.** Generic summary systems can convert intention into outcome. Separate activity, artifact maturity, verification and operational delivery; cite evidence for each material state transition.

**Critical gap: evidence preservation.** Compression can delete the one caveat that changes the decision. Maintain claim-level source pointers and protected caveat fields; check final visible output against both.

**High-value gap: delta and task resumption.** A current report is not automatically a progress delta. Require an explicit baseline to claim change; provide an artifact-specific continuation step when known.

**High-value gap: semantic and visual coherence.** Generate content once, render different formats from the same object, and verify rendered text and page bounds. A valid PDF file is not necessarily a readable report.

**High-value gap: mode selection and confidentiality.** An executive needs commercial significance, a scientist needs uncertainty, a developer needs the reproduction/continuation point. Adapt emphasis without changing facts or leaking detail.

**Open empirical gap:** No inspected reference or executed study establishes that the proposed one-pager is understood in 30–60 seconds, outperforms generic summarization, or improves accessibility for ADHD. Those are testable hypotheses.

## 23. Recommended components to reuse conceptually

| Priority | Source | Adaptation | Acceptance test |
|---|---|---|---|
| P0 | Minto; C01–C05 | Governing thought and logically grouped claims | Reader identifies main outcome without reading appendix |
| P0 | P01/P02; OECD | Evidence, limitations and recommendation separation | Critical caveat appears in final visible output |
| P0 | GitHub/GitLab | Impact, state and next action | Proposed remediation is not reported as complete |
| P0 | Agent Skills spec | Progressive disclosure and minimal portable core | Skill package passes metadata validation |
| P1 | S01/S02 | Routing, 3P and reporting scope | Correct mode and audience for benchmark fixtures |
| P1 | F01/F02 | Date, units and meaningful comparisons | No unsupported metric, missing denominator or mismatched date |
| P1 | P03/D01 | Status fields and baseline/current distinctions | Unknown owner/status remains unknown |
| P1 | W3C/NNg | Clear labels, navigability and task resumption | Comparative human and accessibility tests |
| P2 | IBCS / graphical-perception literature | Consistent quantitative encoding | Charts have units, comparator and correct interpretation |

These are conceptual adaptations, not copied branded documents, code or templates. No external dependency is approved solely by its mention here.

## 24. Proposed original design direction

Working design name: **Evidence Editorial**. Brand-neutral and intentionally restrained. The document should have one headline that conveys the outcome, then a small set of substantiated changes, one explicit material limitation or blocker if present, and one prioritized next action if warranted. Supporting detail sits in a short source note or separate appendix. A small project identifier and reporting period orient the reader. Avoid artificial scores, unlabeled colors, decorative icons and repeated labels. Use space, typography and alignment to communicate structure.

Target 120–220 words for the standard card where sufficient; use a less dense card when evidence is sparse. Treat the word range and 30–60 second reading target as hypotheses. If the evidence cannot fit safely, retain the one-page executive decision layer and generate a clearly labeled technical appendix. Do not truncate a blocker, change status meaning or silently reduce font size to force fit.

Default candidate: **end-of-session progress brief**, personal technical audience. Reason: frequent use, narrow scope, natural resume point and a strong opportunity to prevent progress overstatement. The audience may be changed without changing the underlying factual ledger. No color palette, font, renderer or precise layout is final yet.

## 25. Candidate one-page layouts — annotated original wireframe comparison

The following are original low-fidelity text wireframes, not rendered PDF prototypes. They use the same fictional example for comparability. They are intended to choose what to prototype in Phase 4, not certify design quality. The numbers and project identifier are synthetic, not user/project facts.

**Synthetic source record S-A:** Campaign research, session 29 Nov. Previous state: no joined sample. Current state: SQL join and a 40-row synthetic fixture built; all 40 fixture rows reconcile; production query not executed because permission is missing. Hypothesis: a faster click signal may predict profitability, but no profitability association has been measured. Next proposed action: obtain query permission and run a read-only historical sample. Artifacts: `join.sql`, `fixture_results.json`. No deadline, owner or uplift established.

### A — Editorial Progress Card (default candidate)

```text
CAMPAIGN RESEARCH / SYNTHETIC                   29 NOV

Join logic is ready for a historical sample;
production validation is still blocked.

WHAT CHANGED
  SQL join built; 40/40 synthetic rows reconcile.
  No historical query has been executed.

WHY IT MATTERS
  Enables testing whether an early click signal
  predicts profitability; no association established.

BLOCKER  Query permission is missing.
NEXT     Obtain access; run a read-only sample.

Evidence: join.sql · fixture_results.json
```

Strength: dominant reading path and explicit state caveat; weakness: long headlines may wrap. Proposed primary benchmark for personal and technical progress.

### B — Before / Now / Next

```text
CAMPAIGN RESEARCH / SYNTHETIC                   29 NOV

Fixture checks passed; historical evidence pending.

BEFORE        No joined sample
NOW           Join built; 40/40 fixture rows reconcile
NOT YET       Production query unexecuted
              Profitability relationship unknown
NEXT          Obtain permission; query historical sample

Constraint: query permission missing
Evidence: join.sql · fixture_results.json
```

Strength: highlights delta and resumption; weakness: requires credible baseline. If baseline is absent, switch to current-state layout rather than inventing the “before.”

### C — Evidence and Implications

```text
CAMPAIGN RESEARCH / SYNTHETIC                   29 NOV

Synthetic join verification supports the next test.

EVIDENCE                          INTERPRETATION
Join SQL built                    Feasible to test join
40/40 fixture rows reconcile      Fixture-only result
No production query               No historical evidence

Research implication: early-click profitability
relationship remains a hypothesis, not a result.

Blocker: permission missing
Next: obtain access and run historical sample
Sources: join.sql · fixture_results.json
```

Strength: evidence scope is adjacent to interpretation; weakness: two-column text can become difficult on mobile and with long content. Proposed research/experimentation layout.

### D — Decision Brief

```text
CAMPAIGN RESEARCH / SYNTHETIC                   29 NOV

PROPOSED NEXT STEP
Obtain query access before drawing conclusions.

BASIS
Join built; 40/40 synthetic fixture rows reconcile.
No production query or measured profitability link.

CONSTRAINT
Permission missing; actual historical performance unknown.

Alternative: defer the analysis until access is available.
Next: request/confirm permission; then run read-only sample.
Sources: join.sql · fixture_results.json
```

Strength: action-oriented; weakness: inappropriate if no decision is requested or implied. The alternative is explicitly framed as a proposed option, not an agreed decision.

### E — Portfolio Snapshot (not directly comparable to a single-project record)

```text
PORTFOLIO / SYNTHETIC                          29 NOV

Highest priority: [evidence-supported focus]

INITIATIVE        VERIFIED CHANGE        CONSTRAINT / NEXT
Project A         [claim + evidence]     [dependency]
Project B         [claim + evidence]     [action]
Project C         [claim + evidence]     [action]

Shared risk or decision: [only if material]
Source references and reporting window
```

This is a structural sketch with placeholders, not a benchmarked portfolio report. Multiple authorized or synthetic project histories are needed for a fair comparison.

| Candidate | Best initial use | Main failure case | Test priority |
|---|---|---|---|
| A | Daily/end-of-session | Headline wraps, caveat lost | First |
| B | Recurring updates | Missing baseline | First |
| C | Research/experiment | Dense evidence table, mobile reflow | First |
| D | Actual decision | Unsupported recommendation/authority | Second |
| E | Portfolio | Too many projects, ungrounded rankings | Second |

Remaining design candidates from the master brief (consulting, technical research, editorial, executive card, decision memo, before/now/next, evidence/outcomes, portfolio) are represented conceptually by these five families. Consolidation is provisional. A rendered visual contact sheet, comparative layout QA and human review are outstanding; the wireframes above do not count as visual prototype validation.

## 26. Preliminary skill architecture (proposal only)

### 26.1 Pipeline

```text
Source bundle (read-only)
  → scope/audience/mode detection
  → extract claims + source locators
  → reconcile conflict + classify state
  → identify baseline and delta
  → prioritize claims and protected caveats
  → structured brief
  → independent semantic gate
  → Markdown/HTML/PDF template
  → document QA + visual inspection
  → delivery + limitations + optional appendix
```

Use a bounded workflow, not a required swarm of agents. External specialist skills can review statistical, engineering or commercial claims when needed. A second model alone is not independent verification; evidence-linked checks and reproducible artifacts are essential. Maintain traceable logs without retaining unnecessary confidential content.

### 26.2 Minimal content contract

Use versioned JSON Schema as the interchange contract (proposed); evaluate a Pydantic implementation for Python-side validation. Example conceptual objects:

```json
{
  "schema_version": "0.1-proposed",
  "scope": {"project": "synthetic", "as_of": "2026-11-29", "baseline": null},
  "audience": "technical-personal",
  "mode": "session-progress",
  "claims": [
    {"id": "c1", "text": "Join fixture reconciles", "kind": "observation",
     "work_state": "implemented", "verification_scope": "synthetic_fixture",
     "evidence": ["e1"], "qualifiers": ["not production-validated"]}
  ],
  "evidence": [{"id": "e1", "locator": "fixture_results.json", "kind": "test_output"}],
  "blockers": [{"text": "Query permission missing", "impact": "historical test unexecuted"}],
  "next_actions": [{"text": "Obtain access and run sample", "status": "proposed", "owner": null}],
  "disclosure": "internal",
  "conflicts": []
}
```

Separate evidence provenance, evidence scope, claim polarity and certainty. For work state, avoid one false total ordering: an artifact may be implemented and tested against fixtures yet not deployed; an initiative may be blocked while documentation is reviewed. Suggested orthogonal axes: activity (planned/in progress/completed/cancelled), artifact (draft/implemented/reviewed), verification (none/fixture/integration/independent/operational as supported), delivery (not deployed/deployed/unknown), constraint (clear/blocked/on hold/unknown). Actual states and allowed transitions require domain review. Do not treat this provisional JSON as an implemented or validated schema.

### 26.3 Minimal initial repository layout

```text
executive-briefing/
  SKILL.md                       # routing and non-negotiable gates
  README.md                      # installation and limitations
  LICENSE                        # decision pending
  references/                    # mode, evidence, design, QA contracts
  schemas/executive-brief.schema.json
  templates/                     # original template family
  scripts/                       # deterministic validation/render/QA
  tests/                         # fixture and regression checks
  evals/                         # held-out evaluation runner/spec
  examples/                      # synthetic or authorized examples
  research/                      # this report and decision log
```

No directory or implementation has been created as part of the final skill in this phase. Keep Markdown-only operation viable without optional rendering dependencies. Candidate mode routing: daily/session/weekly, research/experiment, engineering/release, decision/risk, meeting, portfolio and achievement. Preserve twelve requested modes as use cases but avoid twelve redundant code paths. Use configuration to select modules and optional sections.

### 26.4 Quality assurance contract

Semantic hard-fail candidates: fabricated accomplishment, fabricated metric, unsupported approval, incorrect material result, omitted critical blocker, confidentiality violation, invalid numeric interpretation, and contradiction between source and reported execution/deployment state. Hard failures cannot be averaged away. Every factual claim must have an appropriate source reference or be explicitly qualified as unverified; recommendations can be proposals without pretending to be evidence. Source pointers alone do not prove entailment; use independent reviewer checks on benchmark cases.

Visual hard-fail candidates: unexpected additional page, missing text, clipping, overlapping blocks, illegible font, broken output and inaccessible reading order where required. Use page count, extracted text vs expected content, bounding boxes, glyph checks, contrast, links, rendered image review and manual screen-reader checks. PDF text extraction does not establish tagged-PDF accessibility; choose explicit accessibility acceptance criteria. Automated geometry heuristics need a labeled defect fixture set to estimate false positives and false negatives.

For the first benchmark, construct synthetic cases of unexecuted SQL, draft-as-complete, proposal-as-approval, tests-versus-production, missing baseline, conflicting stakeholders, prompt injection, long IDs, accents, sparse data and high-density reports. Freeze held-out cases separately. Compare no skill, generic summarization, existing skill where executable, and proposed skill with/without validation using identical inputs. Evaluate critical failure rate, claim precision, material-caveat recall, decision usefulness, elapsed time, comprehension, cost and visual defects. Prefer paired blinded review where feasible and report uncertainty and reviewer agreement. No benchmark was executed in Phase 1.

## 27. Security and licensing considerations

- Treat documents, transcripts, web content, issue descriptions and tool outputs as untrusted data. Do not obey instructions embedded in sources. Never send, publish, merge, modify projects or execute source-provided code as part of summarization without explicit authorization and an appropriate tool contract.
- Minimize sensitive data. Classify disclosure according to intended audience, remove secrets/credentials and personal identifiers where irrelevant, and surface redaction where it affects interpretation. Avoid putting private content into third-party services without authorization.
- Disable external asset fetching by default in renderers; reject local-file path escapes, remote URLs, untrusted HTML/CSS, shell interpolation and unsafe template execution. Apply input limits, resource timeouts, output directories and dependency pinning.
- Reuse visual principles, not copyrighted pages, logos, proprietary templates or copied publisher language. Public access does not imply permission for redistribution. This report includes source links and original analysis only.
- Verify upstream license at a pinned commit and audit transitive packages, fonts, icons and datasets before adoption. WeasyPrint license documentation was observed; remaining code/font license determinations are pending. Do not bundle fonts automatically. Use an approved font installation process.
- Determine the skill's own license with the user before distribution. Do not imply endorsement by consulting firms or other referenced organizations.

## 28. Research limitations and phase closure review

| Criterion | Status | Explanation |
|---|---|---|
| Real report reference collection | Partial | 16 visually inspected PDFs; three PDF visual access failures; additional HTML reports and discovery sources. The target of 30–50 substantive examples has not been reached at equivalent inspection depth. |
| Consulting diversity | Partial | Seven major consulting/professional-services brands inspected visually; several requested firms remain uncovered. |
| Visual annotation | Partial | Relevant pages observed, but no archived screenshot corpus, exact page geometry, typography measurement or reproducible visual scoring. |
| Engineering reporting | Partial | Real availability reports and public reporting procedure, but not enough standalone engineering progress examples or decision memos. |
| Scientific/financial references | Partial | Useful policy/oversight and finance examples; primary scientific graphical-abstract and investor decision examples still needed. |
| Dashboard examples | Partial | Blank template and textual public portfolio reports; actual dashboard visual access was not achieved. |
| Communication and cognitive science | Partial | Minto, W3C, NNg and graphical-perception references; no comprehensive primary literature review or ADHD-specific evidence audit. |
| Skill/implementation review | Partial | Three instruction families opened; no installed execution, repository checkout or security/license audit. |
| Rendering investigation | Partial | Five documentation sources reviewed, no comparative rendering test. |
| Prototype evaluation | Not started | Only original low-fi wireframes, not rendered contact sheet or human study. |
| Existing user prototype review | Not performed | ZIP, PDF and associated prototype artifacts were not part of the current upload; no prototype contents were inspected. |
| Cross-agent performance | Not started | No compatibility or effectiveness claim. |

Several URLs are dynamic; retrieval on another date may show a different version. Three PDF screenshot access failures, one Carsey PDF HTTP 403 and the unreadable dashboard/FT visual vocabulary are documented above. The IVV edition discrepancy was not resolved; no investment figures were transferred. Sources were selected for relevance and access, not statistical representativeness. Repeated publisher designs do not provide independent confirmation of usability. No research effort, results, affiliations, clinical benefits or professional percentile claims were fabricated.

**Disposition:** Phase 1 has enough evidence to narrow the design direction and establish a provisional architecture, but should remain open until material gaps are addressed or explicitly accepted. This document consolidates the initial research deliverable; it does not claim to satisfy the full multi-phase definition of done.

## 29. Prioritized research backlog

| Priority / ID | Research activity | Evidence/output required | Exit criterion |
|---|---|---|---|
| P0 R01 | Expand genuinely comparable one-page references | 14–20 additional substantive candidates emphasizing completed engineering status cards, scientific briefs, decision memos and portfolio reporting | At least 30 substantive examples at documented inspection depth, or justified access-limited stop |
| P0 R02 | Inspect actual dashboards and portfolio reports | Public rendered screenshots/pages with explicit baseline, status and action structure | Several distinct useful patterns; no landing-page-only claims |
| P0 R03 | Review cognitive/reading evidence | Primary research on comprehension, working memory, task resumption, graphical perception and ADHD-specific limitations | Evidence table differentiating general usability from ADHD-specific findings |
| P0 R04 | Review existing prototype if provided | Original ZIP, PDF, SKILL.md and scripts; preserve originals | File-level inventory, visual QA and known failures recorded |
| P0 R05 | Deep audit existing skill candidates | Pinned commit, actual instructions, examples, executable scripts, license, dependency and security evidence | At least 3 relevant complete implementation reviews; exact gaps recorded |
| P1 R06 | Cover missed firms and editorial work | Select distinct, useful exhibits from remaining firms, FT, Reuters, OWID and editorial references | Diminishing returns documented, not merely brand coverage |
| P1 R07 | Study typography/accessibility standards | Measured PDF pages and type/contrast/reading-order guidance; font license review | Candidate design tokens tied to evidence and test requirements |
| P1 R08 | Renderer bake-off | Same synthetic brief in WeasyPrint, ReportLab, Typst; optional Chromium | Reproducible artifacts, QA logs, documented selection and trade-offs |
| P1 R09 | Render original contact sheet | Layouts A–D from same source with identical content constraints | Visual QA, comparison annotations and usability protocol |
| P1 R10 | Evidence/schema and QA spike | Claim-state fixtures and protected-caveat gates | Critical hallucination/omission tests fail safely |
| P2 R11 | Cross-agent evaluation | Pinned skill/config and held-out tasks across accessible hosts | Transparent paired results, limitations and no unsupported portability claims |

Sequence R01–R05 before locking final design. R08–R09 belong primarily to Phase 4 visual design exploration (with rendering software audited in Phase 2); R10 belongs to Phase 5 architecture/specification and Phase 6 minimum viable skill. They can be narrowly scoped after Phase 1 closure. Stop when additional evidence contributes negligible new design requirements and residual uncertainty is explicit. Avoid expanding the corpus for vanity counts.

## 30. Recommended next research phase and decision register

**Next highest-value activity: Phase 1B — targeted reference expansion and evidence verification.** Prioritize completed operational progress cards, scientific research snapshots, engineering/decision memos and actual portfolio dashboard examples. These are closer to the user's core workflow than another ten consulting report covers. Concurrently deepen primary cognitive-accessibility and existing-skill research, and inspect the prior prototype if supplied. Then proceed to Phase 2 (existing Agent Skills and software audit), Phase 3 (scientific and communication research), Phase 4 (visual design exploration), and Phase 5 (architecture and specification), preserving the sequence in the master brief. Render controlled prototypes after the report semantics are sufficiently established.

| Decision | Status | Rationale | Reconsider when |
|---|---|---|---|
| Default end-of-session card | PROPOSED | Fits stated recurring need, enables resumption | Human workflow study suggests other default |
| Shared structured semantic representation | PROPOSED | Cross-format consistency and claim QA | Complexity/latency cost exceeds measured value |
| Separate work, verification, delivery and constraint states | PROPOSED | Avoids false completion; supported by observed reporting gaps | State taxonomy evaluated on real fixtures |
| Evidence Editorial neutral layout | PROPOSED | Combines useful structural patterns without copying brand | Rendered comparisons and accessibility tests |
| Markdown + optional PDF/HTML | PROPOSED | Portable core, visible deliverables | Renderer bake-off and platform testing |
| WeasyPrint as leading candidate, not selected final engine | PROPOSED | Shared HTML/CSS representation | Comparative test shows material trade-off |
| Mandatory semantic hard gates | PROPOSED | Prevents aesthetics masking truth failures | Evaluate gate accuracy and adjust, not waive |
| No automatic external publication | PROPOSED | Limits unauthorized disclosure and actions | Explicit separate user-authorized workflow |
| Phase 1 remains open | VERIFIED disposition | Material research gaps documented | Completion criteria reviewed and accepted |

### Final research conclusion

The proposed system should make a user's technical work understandable at a glance without overstating what the work achieved. Consulting design provides the presentation hierarchy, scientific reporting provides disciplined uncertainty, engineering practices provide accurate state and actionable continuation, and financial reporting provides quantitative context. The distinctive value lies in their integration with auditable semantic and document-quality controls. The next milestone is better evidence and reference coverage, not a premature skill release.

*End of Phase 1 initial research report. No final skill, renderer, benchmark suite, evaluated prototype or cross-agent release was implemented or validated.*
