# dsa-cp — DSA + CP sprint

Goal 1 workspace: **15 topics in 4 months** (Dec 2026 → Mar 2027).
Base daily: 1 fresh + all confidence-due revisions; stretch is opt-in.
Plan and code version together here.

```
dsa/            # LeetCode / A2Z problem files, one per tracker id
cp/             # CSES / Codeforces
tracker.csv     # queue + revision dates (row order = serving order)
curriculum.md   # the 4-month plan
patterns.md     # pattern -> status (the real progress metric)
review.md       # concept quizzes + contest mistakes
reserve.md      # curated extras, only when a pattern is shaky
notes/          # atomic durable notes (my words)
progress/       # session logs
today.md        # generated daily plan
tools/plan.py   # today / log / status / due / sprint / off / skip
archive/        # old workbooks (untracked)
```

## Daily

```bash
python3 tools/plan.py today                  # write + print today.md
python3 tools/plan.py log <id> <1-5> <min>   # after each attempt
python3 tools/plan.py status                 # counts + pace
python3 tools/plan.py today --fresh 2        # stretch: extra fresh question(s)
python3 tools/plan.py today --revision 1     # stretch: next revision item(s)
python3 tools/plan.py today --stretch        # stretch: 1 extra fresh + 1 revision
```

Daily: 1 fresh problem + all confidence-due revisions. Stretch is optional and opt-in.

## File header (write before coding, not after)

```python
# Problem: <name> | Source: <LC/A2Z/CSES> | Pattern: <name>
# Solved: YYYY-MM-DD | Confidence: <1-5> | Time: <min>
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...
```

`MY INSIGHT` is mandatory. Accepted code with no insight is not revision material.
