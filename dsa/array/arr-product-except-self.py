# Problem: Product of Array Except Self | Source: LC | Pattern: prefix-suffix products - no division
# Solved: 2026-12-27 | Confidence: 5(suffix and prefix) | Time: 3 min 
#
# MY INSIGHT (my words, 1-2 lines):
# brute - running 2 loops and computing the product for each element except itself. [O(n(n-1)) time]
# optimal - using prefix(normal loop) and suffix products(reversed loop) and computing the final result in ans only. [O(n) time]
#
# Complexity: O(n) time, O(1) space
#
# My points to review:
# instead of ans[i], i used ans[nums[i]], which is wrong. ans[i] is the correct one, as we are iterating over the index of nums and not the value of nums.
# 
# REMEMBER (added after review):
# - Second (suffix) loop runs RIGHT-TO-LEFT: `for i in range(n-1, -1, -1)`. Do not
#   hand-roll `while i >= 0: i -= 1` — that was today's bug class.
# - `s = 1` at the right end is forced: the product of nothing is 1 (identity).
#   Using 0 would zero out every answer.
# - Zeros need no special case: a 0 enters via `p` or `s` at exactly the right step.
# - "O(1) space" = extra space; the output array does not count.

class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        suffix = 1
        prefix = 1
        ans = [1]*n

        for i in range(n):
            ans[i] *= prefix
            prefix *= nums[i]

        for i in range(n-1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]
            
        return ans