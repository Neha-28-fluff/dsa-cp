# CP: Complexity from N
**Track:** CP-Python   **Status:** learning   **Last reviewed:** 2026-11-19

## In one line
The constraints on n tell you the intended complexity *before* you design the
algorithm — match the operation count to a ~10^7–10^8/sec budget.

## Explanation (my words)
> TODO: rewrite this in your OWN words.
Each input dimension gets its own constraint; the total cost is the **sum** across
them (e.g. O(n log n) precompute + O(q) queries). Common mapping:
n ≤ 10^6 → O(n)/O(n log n); n ≤ 10^5 → O(n log n); n ≤ 10^3 → O(n²);
n ≤ 500 → O(n³); n ≤ 20 → O(2^n)/O(n·2^n); n ≤ 10 → O(n!).

## Gotchas / edge cases
- **Exponent ≠ multiplier**: 2^n means 2 raised to n (2^20 ≈ 1.05e6), not 2×n.
- Don't drop the **log factor** when summing (n log n + q).
- Multiple inputs (n and q) → cover all dimensions, not just the array size.
- Worst-case vs typical-case: CP grades on actual test data (e.g. Collatz steps
  are tiny in practice though unproven in the worst case).

## Links
- related: [fast-io-python](fast-io-python.md)
