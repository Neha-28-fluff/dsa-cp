# Goal — topic-block plan, 2 new per weekday (5 months)

**Revised 2026-12-21 (v6).** B mapping foundation slice, now scheduled by topic blocks.
Deadline window: **2026-12-21 → 2027-05-21** = **22 weeks / 110 weekdays**.
**Mon–Sat: 2 new questions + confidence-due revisions**; **Sunday: CP / rest / backlog**.
At 2/day × 6 study days/week, 220 new DSA questions need 110 study days
→ finish **Tue 2027-04-27**, leaving ~3.5 weeks (to 2027-05-21) for buffer,
backlog, and extra revision.

- **Active tracker:** **249 rows** = **220 new DSA + 17 kept done/shaky DSA + 12 CP**.
- **Backlog:** full 0x3F catalog **2,878 unique questions** remains in
  `catalog-full.txt` and `questions.csv` (`active` flag).
- **Revision schema unchanged:** `1→1d, 2→3d, 3→7d, 4→14d, 5→30d`; shaky
  `1→1d, 2→2d`. `log` reschedules exactly as before.
- **Revisions run daily Mon–Sat** using the confidence intervals (shaky first,
  then oldest). **Sunday** is CP / rest / backlog (no mandatory DSA fresh or revision).

## Topic schedule (22 weeks)

| # | Topic | Weeks | Dates | New Q (2/day) | Subtopics | Full catalog |
|---:|---|---:|---|---:|---:|---:|
| 1 | Sliding Window & Two Pointers | 2 | 2026-12-21 → 2027-01-01 | 20 | 6 | 288 |
| 2 | Binary Search | 2 | 2027-01-04 → 2027-01-15 | 20 | 4 | 130 |
| 3 | Monotonic Stack | 1 | 2027-01-18 → 2027-01-22 | 10 | 4 | 58 |
| 4 | Grid Graph (DFS/BFS) | 1 | 2027-01-25 → 2027-01-29 | 10 | 4 | 69 |
| 5 | Bit Manipulation | 1 | 2027-02-01 → 2027-02-05 | 10 | 9 | 123 |
| 6 | Graph Algorithms | 3 | 2027-02-08 → 2027-02-26 | 30 | 9 | 166 |
| 7 | Dynamic Programming | 4 | 2027-03-01 → 2027-03-26 | 40 | 19 | 580 |
| 8 | Data Structures | 3 | 2027-03-29 → 2027-04-16 | 30 | 13 | 496 |
| 9 | Math | 1 | 2027-04-19 → 2027-04-23 | 10 | 7 | 221 |
| 10 | Greedy & Thinking | 1 | 2027-04-26 → 2027-04-30 | 10 | 8 | 379 |
| 11 | Linked List, Trees & Backtracking | 2 | 2027-05-03 → 2027-05-14 | 20 | 5 | 322 |
| 12 | Strings | 1 | 2027-05-17 → 2027-05-21 | 10 | 9 | 46 |
| | **Total** | **22** | **2026-12-21 → 2027-05-21** | **220** | **97** | **2,878** |

**Bigger topics get more time:** DP 4 weeks / 40 Q; Graph 3 weeks / 30 Q;
Data Structures 3 weeks / 30 Q; Sliding Window, Binary Search and
Linked List/Trees/Backtracking 2 weeks / 20 Q. Smaller topics are 1 week / 10 Q
so the whole plan still fits the 5-month (~22-week) window.
If you want **every** topic to get at least 2 weeks plus extra for DP/Graph,
that is **27 weeks (~6.3 months, ending ~2027-06-28)** — say the word and I'll
stretch the calendar; right now it is fitted to 2027-05-21.

## Selection rule for the 220

- Per topic, questions are spread round-robin across its subtopics, in 0x3F order.
- Filters: **non-Premium**, **Easy/Medium**, **rating ≤ 1800**, no duplicate slug.
- Kept old done/shaky questions remain untouched (metadata preserved).
- Full per-subtopic active counts: `catalog-counts.md`; active list with links:
  `questions.txt`; full backlog: `catalog-full.txt` / `questions.csv`.

## Daily rhythm

| Day | Base |
|---|---|
| **Mon–Sat** | **2 fresh questions** from the current topic block + **all confidence-due revisions** |
| **Sun** | **CP / rest / backlog** — 1 CSES/CP fresh if available; otherwise rest or clear missed revisions/backlog |
| **Stretch** | opt-in only: `--fresh N` / `--revision N` / `--stretch` |

## Thinking-first rules

1. **Cold attempt first:** 25–30 min per question with no editorial/AI/notes.
   Write the approach + complexity in comments *before* coding.
2. **One hint max** after 25–30 min; then implement from the idea — never paste.
3. **`MY INSIGHT` is mandatory** in your own words; accepted code with no
   insight is not revision material.
4. **Weekend re-solve from scratch** for due revisions; needing notes = log
   `c=2`, it comes back.
5. **No stacking debt:** drop order on a bad day = fresh → day off (weekend
   revisions stay weekend). If 2 new is too heavy, do 1 and note it — never
   stack missed questions onto tomorrow.
6. If a subtopic is `solid` (two different problems cold ≤ 35 min), stop adding
   variants from backlog until it is `shaky`.

## Files

```
questions.txt        # ACTIVE plan: 220 new + 17 done + CP, with topic-block dates + links
catalog-full.txt     # full 2,878-question backlog with links
questions.csv        # full catalog machine-readable + active flag
catalog-counts.md    # active vs full counts (topic + subtopic)
tracker.csv          # source of truth: 249 rows, includes slot/subtopic/lc_id
curriculum.md        # this plan
patterns.md          # 97-subtopic dashboard
today.md             # generated daily plan (2 fresh on weekdays)
tools/plan.py        # today / prep / log / status / due / skip / off / sprint
```

## What changed on 2026-12-21 (v6)

- Topic-block schedule: 12 topics across 22 weeks ending 2027-05-21.
- Weekday load changed from 1 to **2 new questions/day** (220 new total).
- Study days = **Mon–Sat**: 2 fresh + confidence-due revisions; **Sunday = CP / rest / backlog**.
- Active tracker: **249 rows** (220 new + 17 done/shaky + 12 CP); full catalog
  remains backlog. Revision schema unchanged.
