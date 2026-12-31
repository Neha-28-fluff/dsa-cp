# Problem: Intersection of Two Arrays II | Source: LC | Pattern: Sliding Window & Two Pointers / Two-Sequence Two Pointers
# Solved: 2026-12-31 | Confidence: 2(sort first;2pointer or use hashmap and extra array)  | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# hashmap - Use a hashmap to store the frequency of elements in the first array, then iterate through the second array to find common elements.
# 2 pointers - Sort both arrays and use two pointers to find common elements.
# 
# Complexity: O(...) time, O(...) space
# hashmap: O(n + m) time, O(n) space
# 2 pointers: O(n log n + m log m) time, O(1) space (if we don't count the output array)
#
# REMEMBER (added after review):
# - ...


class Solution:
    def intersect(self, nums1, nums2):
        ans = []

        # hasmap approach
        # hashmap = {}
        # for i in nums1:
        #     hashmap[i] = hashmap.get(i, 0) + 1
        
        # for i in nums2:
        #     if i in hashmap and hashmap[i] > 0:
        #         hashmap[i] -= 1
        #         ans.append(i)

        # 2pointer
        nums1.sort()
        nums2.sort()
        n1 = len(nums1)
        n2 = len(nums2)
        i = j = 0
        while i<n1 and j<n2:
            if nums1[i] == nums2[j]:
                ans.append(nums1[i])
                i += 1
                j += 1
            elif nums1[i] > nums2[j]:
                j += 1
            else:
                i += 1

        return ans
