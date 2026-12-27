# Problem: Longest Subarray of 1's After Deleting One Element | Source: LC | Pattern: Sliding Window & Two Pointers / Variable-Size Sliding Window
# Solved: 2026-12-27 | Confidence: 2 (cnt_0 and r-l)  | Time: 10min
#
# MY INSIGHT (my words, 1-2 lines):
# maintain a sliding window with at most one zero, and calculate the length of the window minus one (to account for the deletion).
# length is r-l and not r-l+1 because we are deleting one element (0), so we want the length of the window after deletion.
# 
# Complexity: O(...) time, O(...) space
# O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def longestSubarray(self, nums) -> int:
        l = 0
        best = 0
        cnt_0 = 0
        n = len(nums)
        for r in range(n):
            if nums[r] == 0:
                cnt_0 += 1
            while cnt_0 > 1:
                if nums[l] == 0:
                    cnt_0 -= 1
                l += 1
            best = max(best, r-l)
        return best
