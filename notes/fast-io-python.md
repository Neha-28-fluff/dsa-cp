# CP: Fast I/O in Python
**Track:** CP-Python   **Status:** solid   **Last reviewed:** 2026-09-15

## In one line
Fast I/O means minimizing **Python-level calls** on both input and output by
pushing the bulk work into single C-level operations.

## Explanation (my words)
> TODO: rewrite this in your OWN words.
Input: `sys.stdin.buffer.read().split()` does 1 C-level read of all input and
returns byte-tokens; `int()` works on bytes. Output: `sys.stdout.write` with
`"\n".join(...)` does 1 write, vs 10^6 separate `print()` calls. Also
`sys.setrecursionlimit(300000)` for deep DFS.

## Gotchas / edge cases
- It's the **number of calls**, not which function: `input()` × 10^6 is the
  killer.
- Reading fast but printing in a loop is still slow — output counts too.
- `.split()` on the raw buffer returns `bytes` tokens (e.g. `b'3'`), not str/int.
- Why it matters: TLE, e.g. 10^6 Python-level calls vs 1 C-level call.

## Links
- related: [complexity-from-n](complexity-from-n.md)
