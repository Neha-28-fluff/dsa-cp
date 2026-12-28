# Problem: Adding Spaces to a String | Source: LC | Pattern: Sliding Window & Two Pointers / Two-Sequence Two Pointers
# Solved: 2026-12-28 | Confidence: 4 | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# use a separate list or string
# 
# Complexity: O(...) time, O(...) space
# O(n) time, O(n) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def addSpaces(self, s: str, spaces) -> str:
        j = 0
        m = len(spaces)
        n = len(s)
        ans = []
                                                                                                 
        for i in range(n):
            if j < m and i == spaces[j]:
                ans.append(" ")
                j += 1
            ans.append(s[i])
        
        return ''.join(ans)


