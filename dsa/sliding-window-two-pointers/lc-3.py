# Problem: Longest Substring Without Repeating Characters | Source: LC | Pattern: Sliding Window & Two Pointers / Variable-Size Sliding Window
# Solved: 2026-12-23 | Confidence: 1 | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute- For every index i, check if the substring from i to j has unique characters. If yes, update the max length.
# optimal - use hashset, range of r = 0,n and l starts from 0, while s[r] in h_set, remove s[l] from h_set and increment l. Add s[r] to h_set and update max length.
# 
# Complexity: O(...) time, O(...) space
# brute: O(n^2) time, O(n) space
# optimal: O(n) time, O(n) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # brute
        # ans = 0
        # n = len(s)
        # for i in range(n):            
        #     h_set = set()
        #     for j in range(i, n):
        #         if s[j] in h_set:
        #             break
        #         h_set.add(s[j])
        #         ans = max(ans, j-i+1)

        # optimal
        h_set = set()
        ans = 0
        l = 0
        n = len(s)
        for r in range(n):
            while s[r] in h_set:
                h_set.remove(s[l])
                l += 1
            h_set.add(s[r])
            ans = max(ans, r-l+1)

        return ans
