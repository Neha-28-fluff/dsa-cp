# Goal — 15 DSA topics in 4 months (Dec 2026 → Mar 2027)

**Revised 2026-12-04 (v3); updated 2026-12-16.** Hard deadline **31 Mar 2027**.
Base daily: 1 fresh + all confidence-due revisions. Stretch is opt-in.
CP optional. Start **Fri 2026-12-04** (kickoff day); **Sun 2026-12-06 off**.
Source: [Striver A2Z](https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet),
topics 2–15 only.

Status: `[ ] todo`  `[~] in progress`  `[x] mastered`

## What is in scope

| # | Topic | Mode | Problems |
|---|---|---|---|
| 1 | Arrays | **revision only** | 9 (6 solved/shaky; 3 new in revision slots) |
| 2 | Hashing | revise | 3 |
| 3 | Sorting | revise | 1 session (merge + quick, no LC) |
| 4 | Binary Search | **revision only** | 7 new in revision slots |
| 5 | Stacks & Queues | **new** | 8 (2 already solved) |
| 6 | Strings (basic/medium) | revise | 4 |
| 7 | Recursion | revise | 4 |
| 8 | Linked List | revise | 6 |
| 9 | Bit Manipulation | revise | 4 |
| 10 | Sliding Window / 2 Pointers | revise | 6 (5 window + 1 two-pointer) |
| 11 | Binary Trees | **new** | 7 |
| 12 | BST | **new** | 4 |
| 13 | Heaps | **new** | 4 |
| 14 | Graphs | **new** | 10 |
| 15 | Greedy | **new** | 4 |

**81 rows in `tracker.csv`** = 73 active fresh + 10 revision-slot new (Arrays/Binary Search) + 4 revision-only. Plus **3 mocks**.
Row order = serving order. Arrays and Binary Search unsolved rows are `status=deferred` as of 2026-12-15: they stay out of the daily fresh queue, and one is served as the **new question in a Saturday revision slot** alongside a due re-solve.

**Out of scope until April:** DP, Tries, Strings (advanced), Maths/sieve,
segment trees/Fenwick, Mo's, CHT, DP optimisations. No exceptions.

## The capacity arithmetic

```
Dec 4 → Mar 31              118 days
− 17 Saturdays (revision)   101 fresh slots
                            77 problems + 24 float days
```

3 of the 17 Saturdays are mocks — they replace revision, not fresh slots.
So **77 fresh problems in 101 slots = 24 float days (≈24%)**. The 2026-12-14
change (Friday now fresh) created most of that room. **Weekend surplus is still
the release valve**: every extra hour on Sat/Sun is +1 slot, 1:1. A 3 h weekend
day ≈ +2 problems. The weekday cap is still a hard 60 min.

## Daily rhythm: revision is batched, not interleaved

Revision runs **daily** using the confidence intervals, alongside 1 fresh
problem. There is no hard time cap on the base list: finish 1 fresh + all due
revisions. Extra work is **opt-in stretch** (`plan.py today --fresh N` or
`--revision N`).

| Day | Base | Stretch (on request) |
|---|---|---|
| **Mon–Sun** | 1 fresh + all confidence-due revisions | extra fresh and/or extra revision items |
| **Sat** | 1 fresh (deferred Arrays/BS row if available) + due revisions | extra fresh/revision |

### Stretch rule

1. **Base first.** Due revisions + 1 fresh problem, in that order.
2. **Stretch is only when asked.** Extra fresh or revision questions are added
   via `--fresh N` / `--revision N`; they never appear by default.
3. **Log everything normally** — `plan.py log <id> <conf> <min>` after each
   problem. The queue just moves on; no special accounting.
4. **Surplus buys float, not scope.** It pulls the queue forward (so an ugly
   week costs nothing) and moves the finish date earlier. It does *not* unlock
   DP/Tries/advanced-strings — those start in April regardless.
5. If you finish early, the "extra" is **revision depth** and mocks — not new
   topics.

### The 55-minute fresh block

| Minutes | What |
|---|---|
| 0–5 | Write the approach in comments (pattern, complexity, edge cases) |
| 5–30 | Attempt cold. No editorial, no notes, no AI |
| 30–50 | If stuck: one hint, then the idea. Re-implement from the idea — do not paste |
| 50–55 | `MY INSIGHT` + `REMEMBER` in the file |

Kickoff day of a new topic: **15 min pattern study + 1 easy problem** inside the
same 55 min. If unsolved at 30 min, read the editorial and log **c=2**; the next
day's fresh slot is the same problem re-implemented cold. That is how c=2
becomes c=4.

## Blocks and dates

Order is dependency-driven, not A2Z-order: arrays/BS/hashing first (they are
prerequisites for two pointers, sliding window, monotonic stack), structures
next, graphs last.

| Block | Dates | Topics | Problems | Days | Fresh slots | Float |
|---|---|---|---|---|---|---|
| **A — Revision sweep** | Dec 4 → Jan 3 | Arrays, Hashing, Sorting, BS | 18 | 26 | 21 | +3 |
| **B — Structures** | Jan 4 → Feb 14 | Stacks, Strings, Recursion, LL, Bit, SW | 30 | 36 | 30 | 0 |
| **C — Trees & heaps** | Feb 15 → Mar 7 | Trees, BST, Heaps | 15 | 18 | 15 | 0 |
| **D — Graphs + greedy** | Mar 8 → Mar 31 | Graphs, Greedy | 14 | 21 | 18 | +4 |

Float is front-loaded (block A) and back-loaded (block D). A's spare days are
diagnostic; D's are the graph-overrun insurance.

### Milestones

| Date | Checkpoint | Pass condition |
|---|---|---|
| **Sun 2027-01-03** | M1 — revision sweep | 4 revision topics scored; `patterns.md` updated; each topic `solid` or given 1 extra canonical |
| **Sun 2027-01-31** | M2 — structures | Stacks ≥ 5/6, LL ≥ 4/5, SW ≥ 4/5 fresh at c ≥ 3 |
| **Sun 2027-03-07** | M3 — trees | Trees ≥ 5/7, BST ≥ 3/4, Heaps ≥ 3/4 at c ≥ 3 |
| **Wed 2027-03-24** | M4 — graphs | ≥ 8/10 graphs at c ≥ 3; 2 mocks done |
| **Wed 2027-03-31** | Final | all 15 topics `learning`+; 3 mocks; weak-pattern list for April |

A missed milestone is information: use the block's float, never extend the day.

## Definition of done per topic

`solid` = **two different problems** of that topic solved cold, ≤ 35 min, correct
complexity, no hints. Otherwise `learning`, and it stays in revision. Cold =
unseen problem, no notes, no editorial. Re-solving a known problem proves memory,
not ownership.

## Curation rules

- One canonical per pattern, max one variant. Extras → `reserve.md`.
- Used ~16% of A2Z (81/495 rows) on purpose. The sheet is a menu; `patterns.md`
  is the metric.
- Already cut for the 1 h/day cap: 4 of 7 sorting rows, most of the 49
  linked-list rows, `tree-right-view` (level-order duplicate), `heap-k-closest`
  (top-k duplicate).

## Revision engine

- On solve: `next = today + base[confidence]`; base = 1→1d, 2→3d, 3→7d,
  4→14d, 5→30d. Shaky (c ≤ 2) → 1 day for c=1, 2 days for c=2.
- Sprint mode: **daily** confidence-due revisions, shaky first, then oldest;
  plus 1 fresh problem every day. Deferred Arrays/BS rows serve as Saturday's
  fresh question.
- A re-solve that needs notes is **not** a revision: log c=2, it comes back.

## Mocks (on the listed Saturdays — replaces that day's base block)

| # | Date | Content |
|---|---|---|
| 1 | Sat 2027-03-13 | 1 tree/heap medium, think aloud, 35 min, then self-grade |
| 2 | Sat 2027-03-20 | 1 graph medium, approach written before any code |
| 3 | Sat 2027-03-27 | random medium from all 15 topics, cold, 45 min |

Self-grade: brute force stated? pattern + complexity named before coding? edge
case tested out loud? Well-communicated and buggy ≈ c=3; silent and correct ≈ c=2.
Interviews score the talking.

## CP (optional, slow)

- Swap a **Sunday's fresh problem** for one CSES row. No extra time, no contests
  until April (a 90-min virtual breaks the 1 h cap and costs a day).
- Python is fine; switch to C++ only if a correct algorithm TLEs twice.

## Drop order on a bad day

**Due revisions → fresh problem → day off.** Never stack missed work onto
tomorrow. Float covers lost days, not a 2-hour Tuesday.

## Honest risk register

| Risk | Mitigation |
|---|---|
| Trees or graphs overrun (most likely) | D's +4 float; then drop Greedy's 4th and trim graphs to 8 |
| Adherence < 70% for 2 weeks | cut to 65 problems: drop Sorting, Bit's 4th, Greedy's 3rd–4th, 2 Trees |
| "Just one DP problem" creep | out of scope; park it in an `apr-plan.md` |
| Revision gap grows too long | daily due-list serves c=1 next day; stretch only on request |
| Session expands indefinitely | base is 1 fresh + due revisions; extra questions only when asked |
| Weekend surplus becomes the new baseline | surplus is optional, never expected; the plan is sized to 1 h/day |

## What changed on 2026-12-16

- **Daily confidence revision:** sprint mode serves all due revisions every day
  (shaky first, then oldest) alongside 1 fresh problem.
- **No hard 60-min cap on base:** finish 1 fresh + due revisions; stretch is
  opt-in via `plan.py today --fresh N` / `--revision N` / `--stretch`.
- **Saturday is no longer revision-only:** it serves 1 fresh question (using a
  deferred Arrays/Binary Search row when available) + due revisions.
- `status` pace now counts every non-off day as a fresh slot.

## What changed on 2026-12-15

- **Arrays and Binary Search are revision-only for now.** Remaining unsolved
  Arrays rows (`Set Matrix Zeroes`, `Spiral Matrix`, `Maximum Product Subarray`)
  and all 7 Binary Search rows are `deferred` at the bottom of `tracker.csv`.
- **New/remaining topics moved up** in the fresh queue: Hashing → Sorting →
  Stacks & Queues → Strings → Recursion → Linked List → Bit → Sliding Window →
  Two Pointers → Trees → BST → Heaps → Greedy → Graphs.
- **Saturday revision slots** serve 1 due re-solve (shaky first) + 1 new
  Arrays/Binary Search question from the deferred queue. Solved/shaky Arrays
  rows stay in the normal revision rotation.

## What changed on 2026-12-04 (v3)

- Started **today, Fri 12-04**; **Sun 12-06 marked off** (`plan.py off`).
- Revision moved from a daily 10-min slot to a **Saturday-only 2-item block**
  (B+ option). Weekdays are pure fresh.
- `plan.py sprint` now reads `start` / `end` / `off` dates; Saturdays render as
  revision-only; revision is triaged shaky-first.
- Tracker re-curated to **81 rows / 77 unsolved** (cut `tree-right-view`,
  `heap-k-closest`).
- Mocks fixed to the last three Saturdays so they consume revision slots, not
  fresh ones.
- **Weekend surplus**: Sat/Sun accept extra hours; `today` shows an optional
  stretch list, and `status` reports pace (`solved / slots → ahead|behind`) so
  surplus translates into visible float.

## Files

```
goals/dsa-cp/
├── dsa/<id>.py        # problem files (LeetCode / A2Z)
├── cp/<id>.py         # CSES / Codeforces
├── curriculum.md      # this plan
├── patterns.md        # pattern → status (the real dashboard)
├── tracker.csv        # source of truth; row order = queue order
├── today.md           # generated daily plan
├── reserve.md         # extras, pulled only when a pattern is shaky
├── .sprint-mode       # start / end / off dates
├── tools/plan.py      # today / log / status / due / sprint / off / skip
├── notes/<slug>.md
├── progress/
├── archive/           # legacy workbooks (untracked)
└── review.md          # concept quizzes + contest mistakes only
```

Per-problem header (write before coding; the tutor appends `REMEMBER` after):

```python
# Problem: <name> | Source: <A2Z/LC/CSES> | Pattern: <name>
# Solved: YYYY-MM-DD | Confidence: <1-5> | Time: <min>
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - edge case ...
```
