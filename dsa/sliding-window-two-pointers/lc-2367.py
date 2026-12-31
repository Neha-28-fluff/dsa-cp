# Problem: Number of Arithmetic Triplets | Source: LC | Pattern: Sliding Window & Two Pointers / Three Pointers
# Solved: 2026-12-31 | Confidence: 1(use if else if else, use logic to remember which pointers to move) | Time: 10min
#
# MY INSIGHT (my words, 1-2 lines):
# The key is to use a set for O(1) lookup and iterate through the array to find valid triplets.
# 
# Complexity: O(n) time, O(n) space
#
# REMEMBER (added after review):
# - ...

class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:

        # hashset
        # s = set(nums)
        # ans = 0
        # for i in nums:
        #     if i+diff in s and i+2*diff in s:
        #         ans += 1
        # return ans

        # three pointers
        ans = 0
        i = 0
        j = 1
        k = 2
        n = len(nums)

        while i<n-2 and j < n-1 and k < n:
            if nums[j] - nums[i] < diff:
                j += 1
            elif nums[k] - nums[j] < diff:
                k += 1
            elif nums[j] - nums[i] > diff:
                i += 1
            elif nums[k] - nums[j] > diff:
                j += 1
            else:
                ans += 1
                i += 1
                j += 1
                k += 1
        return ans

