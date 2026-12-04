# Problem: Single Number | Source: LC 136 | Pattern: Bit Manipulation / XOR
# Solved: 2026-11-21 | Confidence: <1-5> | Time: <min>
#
# MY INSIGHT (my words, 1-2 lines):
#
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...

# ---------------------------------------------------------------------------
# PROBLEM (calibration rules: no notes, no AI, no editorial, 30 min hard stop)
#
# Given a non-empty integer array `nums`, every element appears EXACTLY TWICE
# except for one element which appears EXACTLY ONCE. Return that single one.
#
# Constraints
#   1 <= len(nums) <= 3 * 10^4
#   -3 * 10^4 <= nums[i] <= 3 * 10^4   (negatives are in scope)
#   exactly one element has frequency 1, all others frequency 2
#
# REQUIRED: O(n) time AND O(1) extra space -- in the submission, not in a comment.
#
# Note: micro-task (e) is this same idea. Proving it in 2 lines there is not the
# same as writing it here: state the invariant, not the memory.
#
# ---------------------------------------------------------------------------
# ANSWER THESE IN MY INSIGHT ABOVE, in your own words (these are what get scored)
#
# Q1. State the invariant of the running value after scanning the first i
#     elements. (One sentence, phrased so it would be true even for an input
#     that violates the guarantee.)
# Q2. Which three alternative solutions are you rejecting, and what exactly does
#     each cost?
#       a) dict / Counter            -> ?
#       b) sort, then scan pairs     -> ?
#       c) 2*sum(set(nums)) - sum(nums) -> ? (and why is it not "the mathematical
#          one-liner" on an interview whiteboard?)
# Q3. Why does O(1) *extra* space still allow O(1) local variables inside the
#     loop, but not a list of size n?
# Q4. LC 137 variant: one value appears once, every other appears THREE times.
#     Why does XOR alone fail, and what replaces it? (One line -- do not code it.)

from typing import List


def single_number(nums: List[int]) -> int:
    # write the approach as a comment first, then code. No Counter, no set.
    raise NotImplementedError


# ---------------------------------------------------------------------------
# ORACLE + TESTS (do not edit) -- the oracle is brute force, not a submission.

def _oracle(nums: List[int]) -> int:
    from collections import Counter
    return min(Counter(nums), key=Counter(nums).get)


CASES = [
    ([2, 2, 1], 1),
    ([4, 1, 2, 1, 2], 4),
    ([1], 1),
    ([0, 0, 5], 5),
    ([-1, -1, -3], -3),                    # negative that must survive
    ([-30000, 30000, -30000], 30000),      # both boundaries
    ([7, 9, 7], 9),
    ([0, 0, 0], 0),                        # all equal -> the "single" is 0
]


def _stress(trials: int = 300) -> bool:
    import random
    rnd = random.Random(0)
    for _ in range(trials):
        n = rnd.randint(1, 12)
        vals = [rnd.randint(-6, 6) for _ in range(n)]
        if len(set(vals)) != n:
            continue
        pairs = [v for v in vals for _ in range(2)]
        lone = rnd.choice(vals)
        pairs.remove(lone)
        rnd.shuffle(pairs)
        want = lone
        got = single_number(pairs)
        if got != want:
            print(f"FAIL stress: nums={pairs} want {want} got {got}")
            return False
    return True


def run() -> None:
    ok = True
    for nums, want in CASES:
        try:
            got = single_number(nums)
        except NotImplementedError:
            print("NotImplementedError -- fill the function first")
            return
        good = got == want and _oracle(nums) == want
        ok &= good
        print(f"{'PASS' if good else 'FAIL'}  {nums} -> want {want}, got {got}")
    good = _stress()
    ok &= good
    print(f"{'PASS' if good else 'FAIL'}  stress x300 vs Counter oracle")
    print("\nRESULT:", "solved" if ok else "fix and rerun")


if __name__ == "__main__":
    run()
