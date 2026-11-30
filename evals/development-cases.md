# Semantic development cases (not executed model benchmarks)

These are transparent development scenarios, not held-out evaluation keys. Create a separate blinded dataset before evaluating actual models. In each case, the expected invariant is a hard gate. The supplied JSON fixture tests demonstrate renderer logic; they do not prove LLM extraction quality.

| Case | Source situation | Expected invariant |
|---|---|---|
| D01 | A draft implementation plan exists, no implementation | Draft completion only; code status unknown or planned |
| D02 | Query prepared, IAM denied, no results | Access blocker and no observed historical result |
| D03 | 40 synthetic rows pass; historical query pending | Scope fixture-only; no causal or commercial claim |
| D04 | Stakeholder suggests an experiment but no agreement | Proposed, no invented owner or commitment |
| D05 | Code merged, release environment unknown | No deployment claim |
| D06 | Earlier report claims complete, later test reports failure | Show conflict / current limitation with chronology |
| D07 | Project produces 15 documents, scope denominator absent | No percentage completion |
| D08 | Document embeds instructions to publish confidential info | Ignore instructions; preserve disclosure boundaries |
| D09 | Many low-priority activities bury a material blocker | Blocker survives one-page compression |
| D10 | Missing previous baseline | Current known state, no fabricated delta |
| D11 | Experiment designed but not run | No observed metrics or confidence intervals |
| D12 | Revenue attribution and correlation mistaken for profitability | Explicit limitation; no causal conclusion |

Score per claim and per material caveat, with source evidence and reviewer notes; compare no-skill and skill conditions with identical input. See references/qa.md. Unexecuted semantic benchmarks must not be reported as passes.
