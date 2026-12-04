# Plan reset — 2026-11-18

Decisions taken with the learner, and what was built. Supersedes the 2026-11-06
plan and the re-entry diagnostic.

## Learner decisions

1. **Load:** 8–9 fresh DSA/week + 2–3 CP/week + revision, Friday off.
2. **Calibration and new topics run together.**
3. **Recursion and Linked List are calibration topics** (done before, not revised).
4. **Tracking:** CSV + generated `today.md`, not the Excel workbook.
5. **CP cadence:** 3/week (Tue/Thu/Sun) + contest every 2nd Saturday.
6. **Code layout:** `coding/dsa/` and `coding/cp/`.

## What was built

| File | Role |
|---|---|
| `tracker.csv` | 48 seeded rows (36 DSA, 12 CP), row order = queue order |
| `today.md` | generated: Fresh (2 DSA + CP) and Revision (≤2) |
| `tools/plan.py` | `today` / `log` / `status` / `due` / `skip` |
| `patterns.md` | 34-pattern FAANG checklist, the real progress metric |
| `reserve.md` | curated extras, used only when a pattern is shaky |
| `coding/dsa/`, `coding/cp/` | per-problem files with the header template |
| `archive/` | old workbooks, read-only, gitignored |

## Queue shape (first 4 weeks)

| Week | Calibration (2 topics × 2) | New topic (~5) |
|---|---|---|
| 1 | Arrays, Bit Manipulation | Stacks & Queues |
| 2 | Recursion, Binary Search | Stacks & Queues |
| 3 | Strings, Linked List | Heaps |
| 4 | Sorting, Sliding Window / Two Pointers | Heaps |

## Open items

- `review.md` concept items (last tested 2026-09-15) are re-tested during
  calibration weeks 1–2, not in the daily revision slots.
- `setup-and-mechanics.md` is closed; do not reopen unless a quiz fails.
- Old workbook numbers (62 done, 299 left) are history and no longer the metric.
  The metric is `patterns.md` + `tracker.csv`.
- Batch 1 of the queue runs out around week 5. Add Greedy/Trees rows then.

## Daily loop

```bash
cd goals/cp
python3 tools/plan.py today            # writes today.md
# solve, then per problem:
python3 tools/plan.py log <id> <1-5> <minutes>
python3 tools/plan.py status           # counts + what is due
```
