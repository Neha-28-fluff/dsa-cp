# Problem: Max Consecutive Ones | Source: LC | Pattern: Sliding Window & Two Pointers / Grouped Loops
# Solved: 2026-12-30 | Confidence: 3 | Time: 5min
#
# MY INSIGHT (my words, 1-2 lines):
# The key is to keep track of the current consecutive ones and update the maximum as we iterate through the array.
# 
# Complexity: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def findMaxConsecutiveOnes(self, nums) -> int:
        cur = 0
        ans = 0
        for i in nums:
            if i==1:
                cur+=1
            ans = max(ans, cur)
            if i==0:
                cur = 0
        return ans
