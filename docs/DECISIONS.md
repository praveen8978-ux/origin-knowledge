# Decisions

The newest entry wins if two disagree.

| ID | Decision | Reason |
| --- | --- | --- |
| D-001 | Software only, zero-budget MVP | Requirement from the project owner |
| D-002 | Models suggest links. Exact rules set the status | Repeatable and explainable, and models over-retract |
| D-003 | "And" within a support group, "or" between groups | Lets a conclusion survive when another reason remains |
| D-004 | Independence means sharing no source document | Stops copies counting twice. Simple to explain |
| D-005 | The user sets each document's stage | Text similarity cannot show direction |
| D-006 | SQLite and one Python process | Enough for one user, with nothing to manage |
| D-007 | Test link recovery before building the product | It is the greatest risk |
| D-008 | Public demo is static | Free, private and does not sleep |
| D-009 | The report is the main screen, not the graph | Readers care about sentences |
| D-010 | No NetworkX, LangChain or graph database | Not needed. Fewer things to learn and break |
| D-011 | Start a clean repository. Reuse Dissent only after reviewing it | Dissent's code was not reviewed when the plan was written |

## D-012: Focus on link recovery

- Date: 2026-12-28
- Status: accepted
- Situation: OpenLine already keeps claims that have other support, but needs an accepted graph. CLAIM-GRAPH links text by shared words and publishes no accuracy that we found. FreshCtx needs dependencies declared in code.
- Decision: ORIGIN's main contribution is recovering links from ordinary text, with measured accuracy.
- Alternatives: Presenting the impact engine as the new part. Rejected because OpenLine already does this.
- Consequences: Phases 2 and 13 matter most.

## Template for new decisions

```
## D-013: Title
Date:
Status: accepted / replaced by D-xxx
Situation: What forced a decision
Decision: What was chosen
Alternatives: What was rejected and why
Consequences: What becomes easier or harder
```
