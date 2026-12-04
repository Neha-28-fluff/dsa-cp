# Re-entry diagnostic — 2026-11-07 (SUPERSEDED 2026-11-18)

> **Status: superseded.** This diagnostic was never run to completion and
> its results file was never written. It is replaced by
> [calibration.md](calibration.md), which re-baselines the same topics plus
> Recursion and Linked List. Kept for reference only.

Purpose: find out what is actually gone before re-planning. This is **not a test
to pass** — a low score is useful information, a high score saves you a month.

Why these six items: they are all rows you marked `Done`, but with
Confidence ≤ 3 (Bit Manipulation is all `c=1`). We are testing retention of
things you claim to have learned, not new topics.

## Rules

- No notes, no AI, no searching. Python built-ins only.
- **25-minute hard stop** per problem. If stuck, write the approach you would
  take in a comment, then stop. A written approach with no code is not a 0.
- Write the approach as a comment *before* coding.
- Score each item 0–3:

| Score | Meaning |
|---|---|
| 3 | Correct and accepted, within time |
| 2 | Correct idea, buggy / slow / only fixed after reading test output |
| 1 | Wrong approach, or could not finish |
| 0 | No idea where to start |

- If the *pattern itself* was never covered (not just this problem), write
  `NEW` next to the score. `NEW` does not count toward the restart threshold.

## Day 1 — Sat 2026-11-07 (~70 min)

1. **Sorting (20 min).** Implement merge sort on a list of ints. No `sorted`,
   no `list.sort`. Then answer in writing:
   (a) why is it O(n log n)? (b) why O(n) extra space? (c) is it stable, and why?
   — row previously at `c=3`.
2. **Arrays (25 min).** CSES *Maximum Subarray Sum* —
   <https://cses.fi/problemset/task/1643>. `n ≤ 2·10^5`, values `±10^9`.
   Write the algorithm and its time complexity next to your code.
   — previously `c=1` (Kadane).
3. **Bit manipulation (15 min, 3 min each).** No `bin()`, no `bit_count()`:
   - (a) is `n` a power of two?
   - (b) count set bits of `n`
   - (c) set the rightmost unset bit, and unset the rightmost set bit
   - (d) swap two ints without a temp
   - (e) array where every value appears twice except one → find it
   — all previously `c=1`.
4. **5 min.** Fill the results table below.

## Day 2 — Sun 2026-11-08 (~75 min)

5. **Recursion/backtracking (20 min).** LeetCode 90 *Subsets II* —
   <https://leetcode.com/problems/subsets-ii/>. Cold, from scratch.
   — previously `c=3`. (If you finish early, CSES *Creating Strings* as bonus,
   mark `NEW`.)
6. **Strings (15 min).** LeetCode 205 *Isomorphic Strings* —
   <https://leetcode.com/problems/isomorphic-strings/>. — previously `c=3`.
7. **Maths (15 min).** Primality test for `n ≤ 10^12` (trial division to √n).
   Then explain in one line how you would answer 10^6 queries for `n ≤ 10^6`
   differently. — previously `c=4` (prime check only).
8. **Written, 15 min, no code** (these are the open items in `review.md`):
   - `n, q ≤ 10^5`; O(n log n) precompute + O(1) per query → total op count?
     Does it fit?
   - `n ≤ 20` → intended family, approximate op count?
   - Why is `sys.stdin.buffer.read().split()` faster than `int(input())` in a
     loop?
   - Why `sys.stdout.write("\n".join(...))` instead of a `print()` loop?
   - `n = 2·10^5`, O(n²) → verdict? What is the fix, and what is *not* the fix?
9. **5 min.** Fill the results table.

## Results table (fill as you go)

| # | Item | Score | NEW? | Time | Notes |
|---|---|---|---|---|---|
| 1 | Merge sort | | | | |
| 2 | Kadane (CSES 1643) | | | | |
| 3 | Bit micro-tasks | | | | |
| 4 | Subsets II | | | | |
| 5 | Isomorphic strings | | | | |
| 6 | Primality to √n | | | | |
| W | Written (5 items) | /5 | | | |

## Decision rules (Monday 2026-11-09)

Count items at score 0–1, excluding `NEW`:

| Gone/shaky items | Action |
|---|---|
| ≥ 4 | Restart the spine at **Sorting**, curated (7 canonical problems, not 7 rows) |
| 2–3 | Repair those topics Mon–Wed, resume the spine Thu 2026-11-12 |
| ≤ 1 | Repair Monday morning, resume the spine **Tue 2026-11-10** at the Sep 28 rows (Bit Manipulation leftovers + Arrays) |

- Any written answer wrong → goes back into `review.md` as a due item.
- 3+ written wrong → one 30-min Phase 0 re-teach on Monday, then re-test those
  three in writing before resuming.
- Bit Manipulation: if (a)–(e) is not 5/5, it is not `Done` any more. Re-read the
  note, re-do the five micro-tasks, then one CSES *Bit Strings*-class problem.

## Monday 2026-11-09 — repair day

- 10 min: read the results table, pick the 1–2 worst items.
- 50 min: re-derive those ideas from scratch (no solutions available — write the
  invariant / recurrence, then code it).
- 15 min: write/refresh the atomic note in `notes/`.
- 15 min: write `progress/re-entry-diagnostic-results.md` with the verdict and
  the first week's queue.

## Files this produces

- `progress/re-entry-diagnostic-results.md` (created Monday) — the verdict.
- `curriculum.md` — Starting point + queue resume point updated.
- `review.md` — every wrong written answer added with `last tested: 2026-11-08`.
