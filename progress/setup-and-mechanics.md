# Topic: Setup & Mechanics

Status: [~] in progress — Phase 0 (Chunks 1–2 done)

## Covered
- **Chunk 1 — Complexity from N.** Constraints tell you the intended complexity
  *before* you pick an algorithm. Budget ~10^7 (CPython) / 10^8 (PyPy) ops.
  - n ≤ 10^6 → O(n) / O(n log n)
  - n ≤ 10^5 → O(n log n)
  - n ≤ 10^3 → O(n^2)
  - n ≤ 500  → O(n^3)
  - n ≤ 20   → O(2^n) / O(n·2^n)
  - n ≤ 10   → O(n!)
  - Total cost = SUM across all input dimensions (e.g. precompute + q queries).
- **Chunk 2 — Python fast I/O.** `sys.stdin.buffer.read().split()` for 1 C-level
  read; `sys.stdout.write` + `str.join` for 1 C-level write. Minimize Python-level
  calls (10^6 `input()` calls vs 1 `read()`). Input AND output both matter.

## Quiz results (session 2026-09-15)
- Chunk 1 Q1 (choose complexity for n,q ≤ 1e5): WRONG — chose B, missed the q
  dimension; answer D. Lesson: one constraint per input dimension.
- Chunk 1 Q2 (n ≤ 1e6, O(n^2) verdict): right verdict, wrong arithmetic (said
  4e6, actual 1e12).
- Chunk 1 Q3 (n ≤ 20 family): right family, wrong numbers (said 40 / 800;
  actual 2^20 ≈ 1.05e6, 20·2^20 ≈ 2.1e7). Gap: treated exponent as multiplier.
- Chunk 1 Q4 (why constraints drive choice): SOLID.
- Chunk 1 cross-quiz C1 (exponents): CORRECT after re-teach.
- Chunk 1 re-quiz R1 (total ops n log n + q): wrong number (6e5 vs ~1.8e6 —
  dropped log factor), right verdict.
- Chunk 1 R2 (n=1e4, O(n^2)): CORRECT, full arithmetic shown.
- Chunk 1 R3 (2^n vs n^2 in words): CORRECT — exponent slip fixed.
- Chunk 2 Q1 (what does split() output print): partial — knew bytes, didn't
  produce actual output ([b'3', b'1', b'2', b'3']).
- Chunk 2 Q2 (spot the bug): right idea, missed that `print` per element is
  still 10^6 writes → output side slow.
- Chunk 2 Q3 (which sum faster): correct answer, shallow reason (attributed to
  function not to call count).
- Chunk 2 Q4 (why buffer beats input): SOLID.
- Chunk 2 C1–C3: all CORRECT after re-teach.

## Gaps (watch list)
- Don't drop the **log factor** when summing complexity.
- Produce **actual outputs/numbers** in quizzes, don't just restate the premise.
- Fast I/O = number of **Python-level calls**, on input AND output.

## Assigned solve task (solo, no AI)
- **Task 1 — CSES Introductory (Weird Algorithm, Missing Number, Repetitions).**
  Status: [x] DONE (session 2026-09-15).
  - Questionnaire: W1 initially gave definitions not a method → re-taught sum-formula
    & XOR (O(1) space). W2 CORRECT (single-pass Repetitions). W3 no TLE. W4
    (typical vs worst case) not understood → taught; R3 CORRECT after.
  - Re-quiz R1 (two O(1)-space methods): CORRECT. R2 (why set breaks O(1)):
    CORRECT. R3 (worst vs typical): CORRECT.

## Next
- ~~Phase 0: Codeforces basics, fast I/O, complexity-from-N~~ **PHASE 0 CLOSED 2026-09-15.**
- Chunk 3 done: verdicts (TLE/WA/MLE/RE), contest triage. Q1/Q3 correct;
  Q2 too generic (name specific edge cases); Q4 wrong on TLE cause → re-taught
  (fix the exponent, not the constant); Q5 missed the skip-and-scan triage.
  Cross-quiz C1–C3 all CORRECT.
- **NEXT SESSION → Phase 1:** start with sorting + binary search, then assign
  CSES "Sorting and Searching" task.
