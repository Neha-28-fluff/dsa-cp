# Problem: Next Permutation | Source: LC | Pattern: arrays / index math
# Solved: 2026-12-15 | Confidence: 1 | Time: 40 min
#
# MY INSIGHT (my words, 1-2 lines):
# 1. Brute Force – Generate all permutations
# Idea: Generate all possible permutations, sort them lexicographically, and find the permutation immediately after the current one.
# Steps:
# 1. Generate all possible permutations using recursion/backtracking.
# 2. Store all generated permutations.
# 3. Sort the permutations in lexicographical order.
# 4. Find the index of the given array.
# 5. Return the next permutation.
# 6. If it is the last permutation, return the first (ascending) permutation.

# 2. Better – Find next greater permutation using sorting
# Idea: Find the smallest possible increase in the array by changing the rightmost possible position.
# Steps:
# 1. Start from the second-last index and traverse right to left.
# 2. Find the first element smaller than its next element. This is the pivot.
# 3. Traverse from the last index towards the pivot.
# 4. Find the first element greater than the pivot. This is the successor.
# 5. Swap the pivot and successor.
## 6. Sort the elements to the right of the pivot in ascending order.
# 7. If no pivot exists, sort the entire array in ascending order.

# 3. Optimal – Pivot + Successor + Reverse
# Idea: Instead of sorting the suffix, reverse it because it is already in descending order.
# Steps:
# 1. Start from the second-last index and traverse right to left.
# 2. Find the first element smaller than its next element. This is the pivot.
# 3. Traverse from the last index towards the pivot.
# 4. Find the first element greater than the pivot. This is the successor.
# 5. Swap the pivot and successor.
## 6. Reverse the elements to the right of the pivot.
# 7. If no pivot exists, reverse the entire array.
#
# Complexity: O(...) time, O(...) space
# Brute Complexity:
# - Time: O(N! × N log(N!)) approximately, including sorting.
# - Space: O(N! × N) for storing permutations.
# Better Complexity:
# - Time: O(N log N) due to sorting.
# - Space: O(N) for Python's sorting operation.
# Optimal Complexity:
# - Time: O(N).
# - Space: O(1) auxiliary space.
#
# REMEMBER (added after review):
# - ...


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # brute
        # all_perms = sorted(set(permutations(nums)))
        # cur = tuple(nums)
        # idx = all_perms.index(cur)
        # if idx == len(all_perms) - 1:
        #     nums[:] = all_perms[0]
        # else:
        #     nums[:] = all_perms[idx+1]

        n = len(nums)
        idx = -1
        for i in range(n-2, -1,-1):
            if nums[i] < nums[i+1]:
                idx = i
                break
        if idx != -1:
            for i in range(n-1, idx, -1):
                if nums[i] > nums[idx]:
                    nums[i], nums[idx] = nums[idx], nums[i]
                    break

        #  better
        # nums[idx+1:] = sorted(nums[idx+1:])

        # optimal
        l = idx+1
        r = n-1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
