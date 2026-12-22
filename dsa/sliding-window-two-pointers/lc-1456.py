# Problem: Maximum Number of Vowels in a Substring of Given Length | Source: LC | Pattern: Sliding Window & Two Pointers / Fixed-Size Sliding Window
# Solved: 2026-12-21 | Confidence: 4 | Time:8 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - check all possible substrings of size k and count the number of vowels in each substring.
# optimal - use a sliding window of size k, keep track of the count of vowels in the current window using indices, and update the maximum count found so far.
# 
# Complexity: O(...) time, O(...) space
# brute: O(n*k) time, O(1) space
# optimal: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        cur = 0
        for i in range(k):
            if s[i] in "aeiou":
                cur += 1
        max_v = cur
        for r in range(k, n):
            if s[r] in "aeiou":
                cur += 1
            if s[r-k] in "aeiou":
                cur -= 1
            max_v = max(max_v, cur)
        return max_v
