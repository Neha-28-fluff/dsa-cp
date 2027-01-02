# Problem: Consecutive Characters | Source: LC | Pattern: Sliding Window & Two Pointers / Grouped Loops
# Solved: 2027-01-02 | Confidence: 3 | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# use 2 pointers to keep track of the start and end of the current group of characters. Update the maximum length whenever the character changes. use r-l+1 to calculate before incrementing r.
# 
# Complexity: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def maxPower(self, s: str) -> int:
        ans = 0
        n = len(s)
        l = r = 0
        while r < n:
            if s[l] == s[r]:
                ans= max(ans, r-l+1)
                r += 1
            else:
                l = r
            
        return ans
