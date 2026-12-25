# Problem: Reverse String | Source: LC | Pattern: Sliding Window & Two Pointers / Single-Sequence Two Pointers
# Solved: 2026-12-25 | Confidence: 1(forgot the 2 pointer method of reversing) | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# Use two pointers, one at the start and one at the end of the array, and swap elements while moving towards each other.
# 
# Complexity: O(...) time, O(...) space
# O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l = 0
        r = len(s) - 1
        while l < r:
            s[l], s[r] = s[r], s[l]
            l+=1
            r-=1