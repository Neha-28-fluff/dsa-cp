# Problem: Minimum Removals to Balance Array | Source: LC | Pattern: Sliding Window & Two Pointers / Variable-Size Sliding Window
# Solved: 2026-12-27 | Confidence: 1(forgot sorting) | Time: 20 min
#
# MY INSIGHT (my words, 1-2 lines):
# sort and while nums[r] > k * nums[l] : move l forward. Keep track of the largest valid window size (r-l+1)
# min removals = n-largest valid window
# 
# Complexity: O(...) time, O(...) space
# O(nlogn) time for sorting, O(n) time for sliding window, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def minRemoval(self, nums, k: int) -> int:
        l = 0
        n = len(nums)
        ans = 0
        nums.sort()
        
        for r in range(n):
            while nums[r] >k*nums[l]:
                l += 1
            ans = max(ans, r-l+1)  

        return n-ans
                

