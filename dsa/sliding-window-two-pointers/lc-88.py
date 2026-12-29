# Problem: Merge Sorted Array | Source: LC | Pattern: Sliding Window & Two Pointers / Two-Sequence Two Pointers
# Solved: 2026-12-29 | Confidence: 1 | Time: 20 min
#
# MY INSIGHT (my words, 1-2 lines):
# Use two pointers to merge the two sorted arrays in-place, starting from the end.
# 
# Complexity: O(...) time, O(...) space
# O(m+n) time, O(1) space
#
# REMEMBER (added after review):
# - add the remaining elements of nums2 to nums1 if any left after the main loop
# - start from end


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        n1 = m
        n2 = n
        
        i = n1-1
        j = n2-1
        k = m+n-1

        while i >=0 and j >= 0:
            if nums2[j] < nums1[i]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1
