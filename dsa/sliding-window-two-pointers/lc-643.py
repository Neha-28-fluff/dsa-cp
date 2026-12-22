# Problem: Maximum Average Subarray I | Source: LC | Pattern: Sliding Window & Two Pointers / Fixed-Size Sliding Window
# Solved: 2026-12-21 | Confidence: 4 | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - check all possible subarrays of size k and calculate their averages.
# optimal - use a sliding window of size k, keep track of the sum of the current window, and update the maximum sum found so far. 
# substract: arr[r-k] and add arr[r] to the current sum as we slide the window.
# return max sum / k as the maximum average.
# 
# Complexity: O(...) time, O(...) space
# brute: O(n*k) time, O(1) space
# optimal: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def findMaxAverage(self, nums, k: int) -> float:
        n = len(nums)
        if n < k or n == 0:
            return 0

        # optimal
        cur_sum = sum(nums[:k])
        ans = cur_sum

        for r in range(k, n):
            cur_sum += nums[r] - nums[r-k]
            ans = max(cur_sum, ans)

        return ans/k
        