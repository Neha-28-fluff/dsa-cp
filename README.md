# dsa-cp

Solutions for the 4-month DSA + CP sprint (Dec 2026 → Mar 2027).
Plan, tracker and notes live in the `learn` repo: `goals/cp/`.

```
dsa/    # LeetCode / A2Z pattern problems, one file per tracker id
cp/     # CSES / Codeforces
```

Filename = the `id` in `goals/cp/tracker.csv`.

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

Log every solve from the learn repo: `python3 goals/cp/tools/plan.py log <id> <1-5> <min>`.
