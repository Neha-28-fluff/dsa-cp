# Problem: Next Greater Element I | Source: LC | Pattern: monotonic stack
# Solved: 2026-12-20 | Confidence: 2(knew the approach but forgot appending, the -1 thingy for the remaining elements, knew we were storing indices but messed up the greater element assignment) | Time: 15 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - For every element in nums1, find its position in nums2, then search to its right until you find the first greater element.
# better - Instead of repeatedly searching for an element in nums2, preprocess the next greater element for every number and store it in a dictionary using nested loops.
# optimal - Instead of searching for the next greater element repeatedly, use a stack to efficiently track elements whose next greater element hasn't been found yet.
# How the stack works:
# - Maintain a decreasing stack.
# - If the current element is greater than the stack's top, it is the next greater element for that top element.
# - Pop the smaller element and store the answer in the dictionary.
# - Repeat until the stack is empty or its top is greater than the current element.
# - Push the current element.
#
# Complexity: O(...) time, O(...) space
# brute - O(n1*n2) time, O(1) space
# better - O(n2^2 + n1) time, O(n2) space
# optimal - O(n2 + n1) time, O(n2) space
#
# my points to remember:
# - pop when cur element is greater than stack top
# 
# REMEMBER (added after review):
# - After the loop, every element still on the stack has no NGE → set d[x] = -1.
# - The map stores value -> NGE (not index): when popping `smaller`, set d[smaller] = i.
# - Push every element; the stack holds values waiting for a greater element.
# - ...


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n1 = len(nums1)
        n2 = len(nums2)
        ans = []

        # brute
        # for i in range(n1):
        #     idx = nums2.index(nums1[i])
        #     nge = -1

        #     for j in range(idx+1, n2):
        #         if nums2[j] > nums1[i]:
        #             nge = nums2[j]
        #             break
            
        #     ans.append(nge)

        # better
        # d = {}

        # for i in range(n2):
        #     d[nums2[i]] = -1
        #     for j in range(i+1, n2):
        #         if nums2[j] > nums2[i]:
        #             d[nums2[i]] = nums2[j]
        #             break

        # for i in nums1:
        #     ans.append(d[i])

        # optimal
        d = {}
        min_stk = []
        for i in nums2:
            while min_stk and min_stk[-1] < i:
                smaller = min_stk.pop()
                d[smaller] = i
            min_stk.append(i)

        for i in min_stk:
            d[i] = -1

        for i in nums1:
            ans.append(d[i])
 
        return ans
            

