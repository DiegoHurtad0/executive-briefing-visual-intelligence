# Routing and audience profiles
Select one dominant mode; use secondary sections only when meaningful. These are editorial routes, not independent trained agents. Renderers share a single semantic representation.

| Mode | Primary question | Preferred order after headline |
|---|---|---|
| daily | What changed today? | change, finding, implication, constraint, action |
| session | Where did the session leave us? | change, finding, implication, constraint, action |
| weekly | What outcomes and risks matter this week? | change, finding, implication, constraint, action |
| research | What evidence exists and what does it mean? | finding, change, implication, constraint, action |
| engineering | What was implemented and verified? | change, finding, implication, constraint, action |
| experiment | What was actually tested? | finding, change, implication, constraint, action |
| decision | What decision is needed, and why? | decision, finding, alternative, implication, constraint, action |
| meeting | What was agreed vs discussed? | decision, change, finding, constraint, action |
| portfolio | Which initiative needs attention? | change, finding, implication, constraint, action |
| risk | What is blocked and what resolves it? | constraint, finding, implication, alternative, action |
| release | Is release justified by verification? | finding, change, constraint, decision, action |
| learning | What was learned and where can it apply? | change, finding, implication, constraint, action |

The renderer preserves any other supplied roles in stable order after mode-preferred sections; a next-action section is last. A baseline label appears only if supplied with evidence; otherwise the header says current state. No fabricated baseline.

## Audience
- Personal: resume point, meaningful progress, one concrete next step, low cognitive overhead.
- CEO: business implication, opportunity/risk, decisions. No speculative ROI disguised as realized benefit.
- Engineering leadership: implementation, tests, operational readiness, dependency, precise next milestone.
- Data science leadership: question, data scope, actual experiment status, methodological uncertainty, decision threshold.
- Project management: milestone, dependency, owner only if confirmed, no invented schedule.
- External: approved disclosures, clear boundaries, natural language, no unnecessary internal locators or promises.

Use answer-first / BLUF by default. SCQA is useful for a decision needing context; use What/So what/Now what for session reflection, A3 for problem-solving (not forced into a daily card), SBAR for escalation, and management by exception for portfolio. These are adaptations, not proprietary firm templates. Read phase-1.md for research provenance.
