# Project state

Updated: 2026-12-30 | Current phase: 1 | Version: 0.0.0

## Completed (with evidence)

- [x] Starter engine runs on the owner's laptop: 6 tests passed (Windows, Python 3.13.2)
- [x] Public repository created
- [x] Package, first test, checks on GitHub, licence and docs added
- [x] Fresh clone passes on the owner's laptop by following only the README
- [x] Breaking the test on a branch turned GitHub red
- [x] Rival review written: D-012 in [DECISIONS.md](DECISIONS.md)
- [x] Pack checker written: `eval/check_packs.py`
- [x] Pack 1, `hostel-food`: the checker reports 1 pack, 9 links, 0 errors (2026-12-30)
- [x] Pack 2, `campus-wifi`: 21 links. The checker reports 2 packs, 30 links, 0 errors (2026-12-30)
- [x] Label guide written: `eval/label_guide.md`
- [x] S1 retraction saved as an event in packs 1 and 2, with a status for every claim. `check_packs.py` checks events, with 5 tests

## Pending in this phase

Goal: at least 6 packs and 100 links, all labelled by the owner. Now: 2 packs, 30 links.

- [ ] At least 4 more packs, with about 18 links each
- [ ] Second person labels two later packs, not packs 1 or 2 because the guide shows their answers, without seeing the owner's answers, then measure agreement
- [ ] One change event for each remaining pack, with the expected status of every claim

Still open from Phase 0:

- [ ] Owner can explain every file in the repository

## Next step

Write the four sources for pack 3.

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
| 2026-12-30 | In Phase 2, hold out whole packs. Never choose a threshold and score it on the same packs | Scores would look better than they are | 7 |

## Measured results

None yet.

## Hours spent

| Phase | Estimate | Actual |
| --- | --- | --- |
| 0 | 10 | |
| 1 | 14 | |
