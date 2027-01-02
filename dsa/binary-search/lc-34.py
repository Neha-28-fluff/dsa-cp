# Problem: Find First and Last Position of Element in Sorted Array | Source: LC | Pattern: Binary Search / Binary Search
# Solved: 2027-01-02 | Confidence: 3(remeber the check condition for [-1,-1] and ub-1) | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# mid = l+(h-l)//2
# nums[mid] >= target for lb
# nums[mid] > target for ub
# if lb > = n or nums[lb] != target, return [-1,-1]
# 
# Complexity: O(log n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def searchRange(self, nums, target: int):
        def lb(l, h):
            while l <= h:
                mid = l+(h-l)//2
                if nums[mid] >= target:
                    h = mid-1
                else:
                    l = mid+1
            return l

        def ub(l, h):
            while l <= h:
                mid = l+(h-l)//2
                if nums[mid] > target:
                    h = mid-1
                else:
                    l = mid+1
            return l

        l = 0
        h = len(nums) - 1

        first = lb(l, h)

        if first >= len(nums) or nums[first] != target:
            return [-1, -1]

        return [first, ub(l, h)-1]