# Calibration — archived 2026-12-04

**Superseded by the 4-month sprint** ([../curriculum.md](../curriculum.md)).
The old "weeks 1–4 / 8 topics in parallel" model is retired: the revision sweep
(Dec 5 → Jan 3) *is* the calibration now, with a hard date. Keep this file as
history — the day log below is still the record of what was tested and missed.

Original header kept below.

# Calibration — 8 completed topics (weeks 1–4)

Purpose: find out what is actually retained before spending time on it. Not a
test to pass — a low score is useful information.

## Rules

- No notes, no AI, no editorial. 25–35 min per problem, hard stop.
- Write the approach as a comment before coding.
- Score with the standard anchors: 5 cold/optimal, 4 one bug, 3 needed a hint,
  2 needed the idea, 1 could not start.
- Both problems ≥ 3 → topic **owned** (revision only). Any ≤ 2 → add 2 canonical
  problems for that topic, then move on.
- Bit Manipulation also needs the 5 micro-tasks all correct (no `bin()`, no
  `bit_count()`): power of two, count set bits, set/unset rightmost bit, swap
  without temp, find the odd one out.

## Schedule

| Week | Topic | Problem 1 | c | Topic | Problem 2 | c |
|---|---|---|---|---|---|---|
| 1 | Arrays | Product of Array Except Self | 2 | Bit Manipulation | Single Number | |
| 1 | Arrays | Maximum Subarray | 3 | Bit Manipulation | Counting Bits | |
| 2 | Recursion | Letter Combinations of a Phone Number | | Binary Search | Search in Rotated Sorted Array | |
| 2 | Recursion | Permutations | | Binary Search | Koko Eating Bananas | |
| 3 | Strings | Longest Substring Without Repeating Characters | | Linked List | Reverse Linked List | |
| 3 | Strings | Longest Palindromic Substring | | Linked List | Reorder List | |
| 4 | Sorting | Merge Intervals | | Sliding Window | Longest Repeating Character Replacement | |
| 4 | Sorting | Sort Colors | | Sliding Window | Container With Most Water | |

## Micro-tasks (Bit Manipulation, 3 min each)

| # | Task | Done |
|---|---|---|
| a | `n` is a power of two | ✅ 2026-11-21 |
| b | count set bits | ✅ 2026-11-21 |
| c | set rightmost unset bit; unset rightmost set bit | ✅ 2026-11-21 |
| d | swap two ints without a temp | ❌ 2026-11-21 (code ✓, alias trap ✗) |
| e | every value twice except one → find it | ✅ 2026-11-21 |

## Verdict

| Topic | Result | Action |
|---|---|---|
| Arrays | c=2 (PoAES), c=3 (Kadane) | **not owned** — one c<=2; +2 canonical Arrays problems to the queue, no re-teach |
| Bit Manipulation | | |
| Recursion | | |
| Binary Search | | |
| Strings | | |
| Linked List | | |
| Sorting | | |
| Sliding Window / Two Pointers | | |

Fill this in as weeks 1–4 complete, update `patterns.md`, and adjust the queue.

## Day log

### 2026-11-18 (Week 1, Arrays + Stacks)

- **Product of Array Except Self** c=2, 5 min. Peeked at the phrase "prefix and
  suffix" before coding → idea was handed over, so 2 is the honest anchor (3 is
  a nudge that leaves the idea to you). Code correct, O(1) extra space.
- **Valid Parentheses** c=1, 15 min (new topic, not calibration). Final code is
  correct; the rating reflects debugging churn, not knowledge. Bug class: loop
  index direction (reverse traversal) + missing empty-stack check before `pop()`.
- Quiz round 1: Q1 solid; Q2 (invariant) not answered — did not know the term;
  Q3 diagnosis right, failure mode not named; Q4 partly wrong (a counter *with*
  a final balance check does reject `"(("`); Q5 wrong (trap is substring
  membership, not digits).
- **Gap to clear before advancing:** loop invariant as a concept, stack vs.
  counter (what the stack tracks = nesting order), `in` on `str` = substring test.
- **Quiz round 2 (same session):** R1 traced `[2,3,4]` → `[12,8,6]` unaided. R2
  `"(]"` → counter returns True, learner caught that it is wrong. R3 both `True`,
  fix = compare against a tuple/set, not a string. **Passed.**
- **Warm-up failed:** could not do `10^5 x 17`, so the total-ops estimate is still
  missing. Pure arithmetic gap, not CS. Re-test next session.

### 2026-11-19 (Week 1, Arrays + Stacks + CP)

- **Maximum Subarray** c=3, 2 min. Recalled Kadane on sight ("remembered the
  approach, didn't know it was for this problem") — a pattern-to-problem mapping
  gap, not a coding gap. Could not trace its own code afterwards: predicted 0 for
  `[-3,-1,-2]` (actual -1), i.e. thought resetting `ans` clamped `max_s`. Anchored
  at 3, not 4: correct code, wrong mental model. Repeat problem, so it proves
  recall, not ownership.
- **Min Stack** c=2, 15 min. Solved only after looking the idea up. Re-quizzed on
  `>=` vs `>`: missed it first (claimed "maybe the minimum"), then fixed after
  re-teach — real failure is **desync** of the two stacks -> IndexError on
  `getMin()` after `push(0), push(0), pop()`. Also missed that a single `min`
  variable is impossible because min is **not invertible** on pop.
- **Distinct Numbers** (CSES 1621) c=3, 15 min. Sort + count, O(n log n)/O(1);
  needed a hint for the approach. Bonus: found the set-based O(n) alternative
  himself; knew the space trade-off. Understood the `i == 0` guard is about
  all-equal input (`[5,5,5]` -> 0), after a first attempt to justify it with a
  non-breaking case.
- **Valid Parentheses (revision)** c=3, 12 min, from scratch. `"( [ ) ]"` traced
  correctly (fails at index 2), short-circuit order explained, and "no O(1)-space"
  answered with the type-order argument. Promoted from c=1 -> `learning`; still
  needs a **fresh variant** before `solid`.
- **Complexity detour (self-requested, "can't remember it at all"):** re-taught
  the ladder and the constraint table. Q1/Q2/Q3/Q5 right (1e10 TLE, 1.7e6 OK,
  2^20/2.1e6, n*q dead). **Wrong:**
  - `n(n-1)/2` counted as `495000` for n=100 (extra `n` factor) and called
    *slower* than n^2 — constants were dropped and then double-counted.
  - "Constraint vs algorithm" inverted: "complexity grows with the input rather
    than the code".
  - `n <= 20` first read as "O(1), at most 20 operations" — the bound read as a
    count instead of a cap on the exponent.
  Fixed after re-teach: `+1` to exponent doubles (E'), `2^10` for 20->30, and
  499,500 for n=1000 with ratio ~0.5. **Logged as shaky in `review.md`** (3 items,
  next session).

### 2026-11-21 (Sat, Week 1 — Bit Manipulation calibration, micro-task gate)

Drill file: `coding/dsa/bit manipulation/bit-micro-tasks.py` (code + PASS/FAIL
harness). **Code 5/5 PASS, first attempt, ~15 min.**

- a/b/c/e code correct. Fragilities noted in-file: `n == 0` guard vs `n <= 0`
  (negatives pass only by accident of infinite two's complement);
  `while n: n >>= 1` **hangs on n = -1**.
- **WHY misses:** (1) **d-alias — wrong**, answered "yes, still works"; the
  property lost is aliasing (both names → one cell), so step 1 zeroes it and no
  later step can rebuild it. Taught, not derived. (2) c: right answer, carry
  mechanism unnamed (the `n+1` carry zeroes the trailing run of 1s — why `|` is
  required). (3) e: parity facts right, **failure mode** unnamed (two odd-count
  values merge).
- Q2 semantics gap: could not name *why* `swap(a, b)` is safe — immutable ints +
  rebinding of a local name, so parameters never share a cell.
- **Verdict: gate not cleared** (d-alias). Bit Manipulation stays `testing`:
  Counting Bits still pending, plus the d-alias re-test.
- **Single Number deferred to Sun 2026-11-22** (learner: "do it tomorrow"),
  together with PoAES revision. Not stacked on top — moved, per the rules.

**Plan change:** end-sem exams **25 Nov – 2 Dec 2026**. Exam mode enabled
2026-11-21 → **2026-12-02** (`.exam-mode`, `plan.py exam`): 1 fresh + 1
revision/day, 0 CP, 45-min cap, Friday on, contests paused. Habit over volume.
**Normal load resumes 2026-12-03**, no catch-up week.
