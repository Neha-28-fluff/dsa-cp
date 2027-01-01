# Problem: Search Insert Position | Source: LC | Pattern: Binary Search / Binary Search
# Solved: 2027-01-01 | Confidence: 4 | Time: 2 min
#
# MY INSIGHT (my words, 1-2 lines):
# find lb
# 
# Complexity: O(log n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def searchInsert(self, nums, target: int) -> int:
        l = 0
        h = len(nums) - 1
        while l <= h:
            m = l + (h-l) // 2
            if nums[m] >= target:
                h = m - 1
            else:
                l = m+1
        return l