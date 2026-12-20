# Problem: Maximum Subarray | Source: LC | Pattern: Kadane
# Solved: 2026-12-13 | Confidence: 4(cur += i after checking if cur < 0, not before) | Time: 1.5 min
#
# MY INSIGHT (my words, 1-2 lines):
# Take a sum variable and keep adding the current element to it.
# In every iteration, check if the sum is less than 0, if yes then set sum to 0.
# Also find max at every iteration.
#
# Complexity: O(N) time, O(1) space
#
# My points to review:
#  - forgot the kadane's approach
#  - cur += i after checking if cur < 0, not before
# 
# REMEMBER (added after review):
# this called kadane's algo
# nums = [-3, -1, -2] → returns -1, not 0
# - `max_s` must start at `-inf`, not `0`. With `0`, an all-negative array returns
#   0 (the empty subarray), but the problem requires the non-empty best sum.
# - Resetting `ans` does not clamp `max_s`: they are separate variables, and
#   `max_s` only sees real running sums. That is why the `-inf` seed is forced.
# - Reset comes BEFORE the add (`if ans < 0: ans = 0` then `ans += i`).
# - Kadane in one line: a prefix ending here is worth keeping only if positive.

class Solution:
    def maxSubArray(self, nums) -> int:
        max_s = float("-inf")
        cur = 0
        for i in nums:
            if cur < 0:
                cur = 0
            cur += i
            max_s = max(max_s, cur)
        return max_s