# Problem: Two Sum | Source: LC 1 | Pattern: hash lookup (one-pass map)
# Solved: 2026-12-27 | Confidence: 5(hashset) | Time: 2min
#
# MY INSIGHT (my words, 1-2 lines):
# The key insight is to use a hash map to store the values we've seen so far and their indices. When we encounter a new value, we check if its complement (k - value) is already in the hash map. If it is, we've found our pair.
#
# Complexity: O(N) time, O(N) space
#
# My points to review:
# 
# 
# REMEMBER (added after review):
# - **Order matters**: check `t in h` BEFORE `h[val] = i`. Insert-first returns the
#   same element twice (`[3]` with target 6 → `[0,0]`).
# - One element **cannot** be used twice (`[3,2,4]`, 6 → `[1,2]`, never `[0,0]`).
#   Two equal *values* at different indices are fine — that is `[3,3]`, 6 → `[0,1]`.
# - Duplicate values overwrite their index in the map (`[1,1,5]`: `h[1]` goes 0 → 1),
#   and that is safe: the earlier index could only ever produce the same pair.
# - The two-pointer sketch loses the original indices. Sorting `arr` also mutates
#   the caller's list, and to return indices you must sort `(value, index)` pairs
#   → **O(n) space, not O(1)**. Only the hash map is O(n) time *and* returns indices.
# - `[-1, -1]` is unreachable: LC guarantees exactly one answer. For local use,
#   pick a convention (`[]` or `None`) and keep it consistent across problems.
# - LC signature is `class Solution: def twoSum(self, nums, target)` — the local
#   `twoSum(arr, k)` will not be accepted by the judge as-is.
#
# ---
# Check your work against these (expected output in brackets):
#   ([2,7,11,15], 9)          -> [0,1]
#   ([3,2,4], 6)              -> [1,2]
#   ([3,3], 6)                -> [0,1]
#   ([-1,-2,-3,-4,-5], -8)    -> [2,4]   (negatives: the map must not assume > 0)
#   ([0,4,3,0], 0)            -> [0,3]   (duplicate values)
# Edge thinking: can one element be used twice? Is the answer's order free? ans: one element can be used twice, and the order of the answer is free (i.e., [0,1] is the same as [1,0]).


def twoSum(arr, k):
    # n = len(arr)
    # brute: O(n^2) time, O(1) space
    # for i in range(n):
    #     for j in range(i+1, n):
    #         if arr[i]+arr[j] == k:
    #             return [i, j]

    # better for true false, but if rearranges the index with sort; tc: O(nlogn) + O(n) = O(nlogn); sc: O(1)
    # arr.sort()
    # i = 0
    # j = n-1
    # while i < j:
    #     t = arr[i] + arr[j]
    #     if t == k:
    #         return [i, j]
    #     elif t < k:
    #         i += 1
    #     else:
    #         j -= 1

    # optimal
    h = {}
    for i, val in enumerate(arr):
        t = k - val 
        if t in h:
            return [h[t], i]
        h[val] = i   # insert after check to avoid using the same element twice
    return [-1, -1]        
