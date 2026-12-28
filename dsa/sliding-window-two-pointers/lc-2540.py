# Problem: Minimum Common Value | Source: LC | Pattern: Sliding Window & Two Pointers / Two-Sequence Two Pointers
# Solved: 2026-12-28 | Confidence: 3 | Time: 20 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute: for every element in nums1, check if it exists in nums2 and keep track of the minimum common value.
# optimal: Since both arrays are sorted, we can use two pointers to traverse both arrays simultaneously; the 1st same el is the ans as the arrays are already sorted.
# 
# Complexity: O(...) time, O(...) space
# brute: O(n1*n2) time, O(1) space
# optimal: O(n1+n2) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def getCommon(self, nums1, nums2) -> int:
        ans = float("inf")
        n1 = len(nums1)
        n2 = len(nums2)

        # brute
        # for i in nums1:
        #     if i in nums2:
        #         ans = min(ans, i)

        # optimal
        i = 0
        j = 0
        while i < n1 and j < n2:
            if nums1[i] < nums2[j]:
                i += 1
            elif nums2[j] < nums1[i]:
                j += 1
            else:
                # ans = min(ans, nums1[i])
                # i += 1
                # j += 1
                return nums1[i]
        if ans == float("inf"):
            return -1