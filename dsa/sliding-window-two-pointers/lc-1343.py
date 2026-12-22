# Problem: Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold | Source: LC | Pattern: Sliding Window & Two Pointers / Fixed-Size Sliding Window
# Solved: 2026-12-22 | Confidence: 4 | Time: 8 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute: For every subarray of size k, calculate the average and check if it is greater than or equal to threshold.
# optimal: Use a sliding window of size k to maintain the sum of the current subarray

# Complexity: O(...) time, O(...) space
# brute: O(n*k) time, O(1) space
# optimal: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def numOfSubarrays(self, arr, k: int, t: int) -> int:
        cnt = 0
        cur_sum = sum(arr[:k])
        if cur_sum/k >= t:
            cnt+=1
        for r in range(k, len(arr)):
            cur_sum += arr[r] - arr[r-k]
            if cur_sum/k >= t:
                cnt+=1
        return cnt
