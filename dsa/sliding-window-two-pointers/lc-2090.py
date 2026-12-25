# Problem: K Radius Subarray Averages | Source: LC | Pattern: Sliding Window & Two Pointers / Fixed-Size Sliding Window
# Solved: 2026-12-23 | Confidence: 2(remeber the ranges and what to add and subtract) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute: For every index i, check if the subarray of length 2k+1 exists. If yes, calculate the sum of the subarray and take the average. range - k, n-k
# optimal: Use a sliding window of size 2k+1. Maintain the sum of the current window. For each new index, update the sum by adding the new element and subtracting the element that is no longer in the window. 
# range: K+1, n-k
# add: k+r, suntract: r-k-1
# total elements in the window = 2k+1
# remember the edge case, window size greater than elements in the array, return [-1]*n

# Complexity: O(...) time, O(...) space
# brute: O(n*k) time, O(1) space
# optimal: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - window = 2k+1; answers only at indices k..n-k-1 (range k+1, n-k after ans[k])
# - add nums[r+k], subtract nums[r-k-1]
# - if 2k+1 > n, return [-1]*n


class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        n= len(nums)
        ans = [-1]*n
        tot = (2*k+1)

        if tot > n:
            return ans

        # brute
        # for r in range(k, n-k):
            # ans[r] = sum(nums[r-k:k+r+1]) // tot

        # optimal
        cur_s = sum(nums[:tot])
        ans[k] = cur_s // tot

        for r in range(k+1, n-k):
            cur_s += nums[r+k] - nums[r-k-1]
            ans[r] = cur_s // tot

        return ans

