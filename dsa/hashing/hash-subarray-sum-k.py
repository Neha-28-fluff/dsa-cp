# Problem: Subarray Sum Equals K | Source: LC | Pattern: hashing / prefix + count map
# Solved: 2026-12-27 | Confidence: 3(forgot d = {0: 1} and target = cur - k) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute : run 2 nested loops and check every combination of subarrays and check if sum == k (dont stop even if found one, as there can be multiple subarrays and negative numbers)
# optimal: use a hash map to store the frequency of prefix sums and check if the difference between the current prefix sum and k exists in the hash map.
#
# Complexity: O(...) time, O(...) space
# optimal: O(n) time, O(n) space
#
# my points to remember:
# start with dictionary having 0:1 to account for the case when the subarray starts from index 0. eg. nums = [1, 2, 3], k = 3, prefix sum at index 1 is 3, so we need to check if prefix sum - k = 0 exists in the dictionary.
# target = cur - k and not k - cur, because we want to find if there exists a prefix sum that when added to k gives us the current prefix sum. If such a prefix sum exists, it means there is a subarray that sums to k.
# subarray means contiguous elements, so we are looking for a prefix sum that when subtracted from the current prefix sum gives us k. Hence, cur - target = k => target = cur - k.
# remember - h = {0:1}, cur += 1, target = cur - k, h[cur] = h.get(cur, 0) + 1
# 
# REMEMBER (added after review):
# - ...


class Solution:
    def subarraySum(self, nums, k: int) -> int:
        h = {0: 1}
        cur = 0
        ans = 0
        for i in nums:
            cur += i
            target = cur - k
            if target in h:
                ans += h[target]
            h[cur] = h.get(cur, 0) + 1
        return ans
