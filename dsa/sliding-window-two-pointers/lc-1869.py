# Problem: Longer Contiguous Segments of Ones than Zeros | Source: LC | Pattern: Sliding Window & Two Pointers / Grouped Loops
# Solved: 2026-12-31 | Confidence: 1 | Time:20 min
#
# MY INSIGHT (my words, 1-2 lines):
# use 2 pointers to find the length of contiguous segments of 1s and 0s. Keep track of the maximum length of 1s and 0s. 
# 
# Complexity: O(n) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        max_1 = 0
        max_0 = 0
        l = 0
        r = 0
        n = len(s)

        while r < n:
            if s[r] == s[l]:
                
                if s[l] == '1':
                    max_1 = max(max_1, r-l+1)
                else:
                    max_0 = max(max_0, r-l+1)
                r += 1
            else:
                l = r


        if max_1 > max_0:
            return True
        return False