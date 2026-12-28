# Project state

Updated: 2026-12-28 | Current phase: 0 | Version: 0.0.0

## Completed (with evidence)

- [x] Starter engine runs on the owner's laptop: 6 tests passed (Windows, Python 3.13.2)
- [x] Public repository created
- [x] Package, first test, checks on GitHub, licence and docs added

## Pending in this phase

- [x] Fresh clone passes on the owner's laptop by following only the README
- [x] Break the test on a branch and confirm that GitHub turns red
- [ ] Owner can explain every file in the repository

## Next step

Explain every file in the repository, then start Phase 1: read OpenLine Claim Graph.

## Bugs

These are in the starter engine, which is not in this repository yet. Fix them in Phase 3.

| ID | Problem | How to reproduce | Status |
| --- | --- | --- | --- |
| B-001 | Losing a source can show "unaffected" instead of "weakened" | 17 independent sources support one claim, remove one. Cause: `MAX_REASONS = 16` | Open |
| B-002 | `strength()` undercounts when reasons overlap | Reasons A+B, A+C and B+D. Remove C: 2 falls to 1, but it reports "unaffected" | Open |
| B-003 | A claim with only a suggested link always shows "needs review" | Retract an unrelated source | Open |

## Changes to the plan

| Date | Change | Reason | Sections affected |
| --- | --- | --- | --- |
| 2026-12-28 | Python 3.12 or newer, tested on 3.12 and 3.13 | The owner's laptop has 3.13.2 | 5, 7 |

## Measured results

None yet.

## Hours spent

| Phase | Estimate | Actual |
| --- | --- | --- |
| 0 | 10 | |
