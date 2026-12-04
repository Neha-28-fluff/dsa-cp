# CP Notes & Concept Review

Role: **patterns, concept quizzes, and contest mistakes only** — NOT a problem
queue. Solved problems and their revision dates live in `tracker.csv`.

Format: `- [topic] question — last tested: YYYY-MM-DD (result)`
Re-test rule (SM-2-lite): missed/shaky → next session; got it → ~3 sessions →
~1 week → ~1 month. For coding items, re-solve from scratch.

## Due — next session Sat 2026-12-05 (sprint starts)

_Concepts are re-tested on **Saturday**, inside the revision block (after the
2 re-solves, if there is time). Max one new concept re-test per week; the rest
stay queued. Sprint starts Fri 2026-12-04._

- [complexity-constants] `n(n-1)/2` vs `n²`: same class or not? (missed
  2026-11-19: gave `495000` for n=100 and called it *slower* than n²) — re-test
  next session. Trap: multiplying by n an extra time; constants never change the
  class.
- [complexity-from-n] `n ≤ 20` vs `n ≤ 10`: families + op counts (missed
  2026-11-19: called it "O(1), max 20 operations" — read the bound as a count,
  not as a cap on the exponent) — re-test next session.
- [stack-shortcircuit] `if not stk or d[stk.pop()] != s[i]` — why does the order
  matter? — tested 2026-11-19: correct (IndexError on empty pop). ~3 sessions.
- [stack-design] Min Stack: why `>=` (not `>`) when pushing to the aux stack, and
  what breaks on `push(0), push(0), pop()`? — tested 2026-11-19: fixed after
  re-teach (desync → IndexError). Re-test in ~3 sessions.
- [complexity-from-n] Constraint vs algorithm direction (missed 2026-11-19:
  said"complexity grows with the input rather than the code") — re-test in ~3
  sessions.

Added 2026-11-21 (bit gate):

- [bit-xor-swap] XOR swap with an **aliased** pair (`arr[i], arr[i]`): what does
  it return, and why? — **tested 2026-11-21:** Q1 ✓ (`[..., 0]`, step 1 zeroes
  it, 2–3 keep it 0); Q2 half (right verdicts, could not name the semantics:
  immutable ints + rebinding, so params never alias); Q3 not derived — taught.
  **Re-test 2026-12-05:** the one-sentence semantics answer, no notes.
- [bit-carry] `n | (n + 1)`: which bits does the carry destroy, and why is the
  `|` not optional? (2026-11-21: half-right — "flips the rightmost unset bit",
  did not name the trailing-1 run) — re-test in ~3 sessions.
- [bit-parity] XOR records parity only: two distinct values with odd counts.
  (2026-11-21: got `x^x=0`, `x^0=x`; did not name the merge failure) — re-test
  in ~3 sessions.
- [bit-negatives] `while n: n >>= 1` on `n = -1`. (guard note, 2026-11-21) —
  re-test in ~3 sessions.

_Nothing else due. Concept items live above; the list below is the old-plan
backlog, tested opportunistically._

## Carried over from the old plan (all last tested 2026-09-15)

- [complexity-from-n] `n, q ≤ 10^5`, O(n log n) precompute + O(1) per query —
  total op count, and does it fit? (was shaky on the number) — **tested 2026-11-18:**
  could not do `10^5 × 17`. Re-test next session with the arithmetic laid out.
  — **re-test 2026-11-18 (same session):** `2×10^5` squared → 4×10^10 ✓,
  `10^6 × 20` → 2×10^7 ✓, `2×10^7 / 10^7` → 2 s, does not fit ✓. **Passed.**
  Next re-test in ~3 sessions (trap last time: 4×10^10 ≈ 4000 s, not "just over 1 s").
- [complexity-from-n] `n ≤ 20`: intended family and rough op count? (was wrong
  on exponent arithmetic; 2^20 ≈ 1.05e6) — **tested 2026-11-19:** answered
  "O(1), max 20 operations" ✗. Re-taught as a cap on the exponent; moved to
  **Due** above for the next session.
- [fast-io] Why is `sum(map(int, sys.stdin.buffer.read().split()))` faster than
  `int(input())` in a loop? (shaky on the "why") — **tested 2026-11-19:** got
  "reads all at once" but could not name the costs ✗. Re-test next session:
  one read vs n calls, and C-level loop vs Python bytecode per number.
- [fast-io] Why `sys.stdout.write("\n".join(...))` over a `print()` loop?
- [verdicts] n=2e5, O(n^2) → TLE. Fix vs non-fix? (fix the exponent, not the
  constant)
- [contest-triage] 40 min in, A done, B stalled 25 min, C looks like known
  prefix-sum. What do you do? (correct, add the 20-min rule)

## Contest mistakes

_None yet. One line per mistake here, with the date._
