# Problem: Bit Manipulation micro-task gate | Source: internal | Pattern: bit tricks
# Session: 2026-11-21 | Budget: 15 min total, ~3 min each | confidence : 1 (had to look up the answers)
#
# RULES
# - No bin(), no int.bit_count(), no AI, no notes.
# - O(1) where stated; no bit-strings.
# - Answer the "why" line too -- that is what is actually being measured.
#
# SCORING
# - All 5 correct + all "why" answers -> gate cleared.
# - Any miss -> the broken trick goes into review.md, re-tested next session.
#
# Run:  python3 "coding/dsa/bit manipulation/bit-micro-tasks.py"


# ---------------------------------------------------------------- a) 3 min
def is_power_of_two(n: int) -> bool:
    """True iff n == 2**k for some integer k >= 0. Any int in, incl. 0/negatives.

    Must be O(1): one expression, no loop, no bit-string.
    Check: 1 -> True, 3 -> False, 0 -> ?, -8 -> ?
    """
    if n == 0:
        return False
    # NOTE (2026-11-21): prefer `if n <= 0` -- it states the intent ("powers of
    # two are positive"). `n == 0` only works because for negatives the trick
    # fails by accident: -8 & -9 == -16, not 0. It works because Python ints are
    # unbounded, i.e. "infinite two's complement" -- never argue from 32 bits.
    return (n & (n-1)) == 0

WHY_A = "comparing the binary of n with the binary of n-1 as if n is a power of 2, then only the leading bit is set and (n-1) has all all ones except the leading 0, so doing & will result in 0;" \
"0 slips through because 0 & -1 = 0."  # what are you comparing against, and how does 0 slip through?

# SHARPENED: a power of two has exactly ONE set bit, so n-1 has that bit at 0 and
# EVERY lower bit at 1 -> the AND is 0. 0 slips through because the condition is
# vacuously true: 0 has no set bits, so "clear the rightmost set bit" is a no-op
# and 0 stays 0. `0 & -1 == 0` is the arithmetic, not the reason. Correct answer:
# `n > 0 and n & (n - 1) == 0`.

# ---------------------------------------------------------------- b) 3 min
def count_bits(n: int) -> int:
    """Number of 1-bits in n (n >= 0). O(popcount) or O(32), no str conversion.

    Check: 0 -> 0, 7 -> 3, 8 -> 1, 2**31 - 1 -> 31
    """
    cnt = 0
    while n:
        n = n & (n-1)
        cnt += 1
    return cnt

def count_bits_shift(n: int) -> int:
    """Same answer, implemented with a shift instead of the n &= n-1 trick."""
    # NOTE (2026-11-21): correct for n >= 0 ONLY. `while n: n >>= 1` HANGS on
    # n = -1, because -1 >> 1 == -1 forever (arithmetic shift preserves sign).
    # Same trap as a swap/binary-search loop that shifts a possibly negative
    # value. If the domain is not guaranteed, bound it: `for _ in range(32)`.
    cnt = 0
    while n:
        cnt += n&1
        n = n >> 1
    return cnt

WHY_B = "we can count bits using 2 ways: the n & (n-1) trick which clears the rightmost set bit in each iteration, and the right shift method which checks each bit individually. The first method is more efficient as it only iterates as many times as there are 1-bits in the number, while the second method always iterates 32 times."  # what does n & (n-1) clear, and why popcount iterations, not 32?


# ---------------------------------------------------------------- c) 3 min
def set_rightmost_unset_bit(n: int) -> int:
    """Lowest 0-bit becomes 1. O(1). Edge: n = 0.

    Check: 0b1010_0100 -> lowest 0 (bit 0) becomes 1
    """
    return n | (n+1)


def unset_rightmost_set_bit(n: int) -> int:
    """Lowest 1-bit becomes 0. O(1). Edge: n = 0.

    Check: 0b1010_0100 -> bit 2 cleared; 0b1000 -> 0; 0 -> 0
    """
    return n & (n-1)

WHY_C = "n & (n-1) clears the rightmost set bit, while n | (n+1) sets the rightmost unset bit. This is because n-1 flips all the bits after the rightmost set bit, and n+1 adds 1 to the number, which flips the rightmost unset bit."  # which is n & (n-1) and which is n | (n+1), and why (borrow/carry)?

# SHARPENED (the half that was missing is the carry destroying the trailing 1s,
# which is why the `|` is not cosmetic):
#
#   n      = 0b1011_0111  (183)   rightmost unset bit = bit 3
#   n + 1  = 0b1011_1000  (184)   carry ran through bits 0-2, ZEROING them
#   n | n+1= 0b1011_1111  (191)   OR puts those three 1s back
#
# So: n-1 -> borrow turns the rightmost 1 into 0 and every bit below it into 1,
# so `&` wipes exactly that one bit. n+1 -> carry turns the trailing run of 1s
# into 0 and the first 0 into 1, so `|` must restore the run.


# ---------------------------------------------------------------- d) 2 min
def swap(a: int, b: int) -> tuple[int, int]:
    """Swap with XOR only: no third variable, no tuple unpacking."""
    a = a^b
    b = a^b
    a = a^b
    return a, b

WHY_D = "The 3rd XOR uses the already-updated a because after the first XOR, a contains the result of a^b. When we do a^b again, we are essentially doing (a^b)^b and b got updated to a, which simplifies a to b."  # why must the 3rd XOR use the already-updated a?
ALIAS_D = "yes"  # does XOR swap still work if a and b are the same variable?

# SHARPENED (right shape, garbled direction -- write it as substitutions, never
# as prose):
#
#   a = A^B          # original A is now gone -- this is the ONLY copy of A^B
#   b = B^(A^B) = A
#   a = (A^B)^A = B  # must read the updated a (holds A^B), not the original
#
# ALIAS_D: **WRONG**. Answer is NO -- see the alias task (d2) below.


# ---------------------------------------------------------------- e) 2 min
def single_number(nums: list[int]) -> int:
    """Every element appears twice except one; return it. O(n) time, O(1) space.

    No Counter, no set, no sorting.
    Check: [2,2,1] -> 1, [4,1,2,1,2] -> 4, [1] -> 1, [0,0,5] -> 5
    """
    ans = 0
    for i in nums:
        ans ^= i
    return ans

WHY_E = "The two facts about XOR are: x^x = 0 and x^0 = x. The order is irrelevant because XOR is commutative and associative.  If a number appears three times because XOR cancels pairs (x ^ x = 0) but leaves a leftover when a number appears an odd number of times, so three appearances reduce to one appearance rather than zero."  # the two facts about x^x and x^0, why order is irrelevant,
#            and why the trick dies if one value appears three times

# SHARPENED: the two facts and commutativity/associativity are right; the FAILURE
# MODE was not named. XOR records PARITY ONLY. So it cannot separate two values
# that both have odd multiplicity:
#   [a, a, a, b, b, b, c] -> a^b^c, not "the single one".
# A triple on its own is harmless (3 is odd -> survives) -- which is exactly why
# "appears once, others appear three times" (LC 137) needs mod-3 bit counting,
# not XOR.


# ---------------------------------------------------------------- d2) alias trap
# Expanded question (2 min). Read, predict, THEN run it.
#
#   def bad_swap(arr, i, j):
#       arr[i] ^= arr[j]
#       arr[j] ^= arr[i]
#       arr[i] ^= arr[j]
#
# Q1. bad_swap(arr, 3, 3) with arr = [10, 20, 30, 42] -> what is arr after?
# Q2. bad_swap(arr, 2, 5) -> does it swap correctly? Does your `swap(a, b)` above
#     ever hit this? Why (name the Python semantics)?
# Q3. Name the property whose loss makes step 1 destroy the value, and why no
#     later step can recover it.
#
# Answer here, then run the demo at the bottom to confirm.
ALIAS_Q1 = "[10, 20, 30, 0] -- x^x = 0, and steps 2-3 keep it 0."
ALIAS_Q2 = "(a) yes, bad_swap(arr, 2, 5) swaps correctly. (b) no, swap(a, b) never " \
           "hits i == j. Semantics: not answered."
ALIAS_Q3 = "Aliasing: both expressions name the SAME cell, so step 1 destroys the " \
           "only copy of the value (42 -> 0); steps 2-3 only ever see 0, and XOR " \
           "cannot rebuild a value from two equal operands."

# WHY_A2 (you answered: "no, idk the semantics" -- restate from memory next session):
#   Python ints are IMMUTABLE. A parameter is a local name bound to an object, and
#   `a = a ^ b` REBINDS that local name -- it never mutates the caller's variable.
#   So two parameters can never be the same cell, and swap(a, b) is structurally
#   safe. Aliasing only exists through MUTABLES, i.e. list slots -- which is why
#   bad_swap(arr, i, i) is the version that breaks.
#
# ALIAS_Q3 was taught, not derived (2026-11-21). Re-explain it in one sentence
# from scratch on 2026-11-22 without looking here.


# ---------------------------------------------------------------- checks
CASES_A = [(1, True), (2, True), (3, False), (0, False), (1024, True), (-8, False)]
CASES_B = [(0, 0), (7, 3), (8, 1), (2**31 - 1, 31)]
CASES_C = [(0b1010_0100, 0b1010_0101, 0b1010_0000), (0b0111, 0b1111, 0b0110),
           (0b1000, 0b1001, 0), (0, 1, 0)]
CASES_D = [(3, 5), (0, 7), (-1, -1)]
CASES_E = [([2, 2, 1], 1), ([4, 1, 2, 1, 2], 4), ([1], 1), ([0, 0, 5], 5)]


def bad_swap(arr: list, i: int, j: int) -> None:
    """In-place XOR swap -- the version that breaks on i == j."""
    arr[i] ^= arr[j]
    arr[j] ^= arr[i]
    arr[i] ^= arr[j]


def run() -> None:
    ok = True

    def check(label: str, want, got):
        nonlocal ok
        good = want == got
        ok &= good
        print(f"{'PASS' if good else 'FAIL'}  {label}: want {want!r}, got {got!r}")

    for n, want in CASES_A:
        check(f"a is_power_of_two({n})", want, is_power_of_two(n))
    for n, want in CASES_B:
        check(f"b count_bits({n})", want, count_bits(n))
        check(f"b count_bits_shift({n})", want, count_bits_shift(n))
    for n, want_set, want_unset in CASES_C:
        check(f"c set({bin(n)[2:]:>8})", want_set, set_rightmost_unset_bit(n))
        check(f"c unset({bin(n)[2:]:>8})", want_unset, unset_rightmost_set_bit(n))
    for a, b in CASES_D:
        check(f"d swap({a}, {b})", (b, a), swap(a, b))
    for nums, want in CASES_E:
        check(f"e single_number({nums})", want, single_number(nums))

    if any((ALIAS_Q1, ALIAS_Q2, ALIAS_Q3)):
        arr = [10, 20, 30, 42]
        bad_swap(arr, 3, 3)
        print(f"\nd2 demo: bad_swap(arr, 3, 3) -> {arr}")
    print("\nd2 answers:", ALIAS_Q1 or "(empty)", "|", ALIAS_Q2 or "(empty)",
          "|", ALIAS_Q3 or "(empty)")

    print("\nWHY answers:")
    for tag, ans in (("a", WHY_A), ("b", WHY_B), ("c", WHY_C),
                     ("d", WHY_D), ("d-alias", ALIAS_D), ("e", WHY_E)):
        print(f"  {tag}: {ans or '(empty -- not scored as correct)'}")

    print("\nCODE CHECKS:", "all pass" if ok else "failing cases")
    print("GATE: manual -- 2026-11-21 review missed d-alias; clear it when d2 is answered")


if __name__ == "__main__":
    run()
