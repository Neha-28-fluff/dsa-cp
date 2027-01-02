# Problem: Binary Search | Source: LC | Pattern: Binary Search / Binary Search
# Solved: 2027-01-02 | Confidence: 5 | Time:5 min
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def search(self, nums, target: int) -> int:
        l = 0
        h = len(nums) - 1
        while l <= h:
            m = l +(h-l) // 2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                h = m-1
            else:
                l = m+1
            
        return -1
