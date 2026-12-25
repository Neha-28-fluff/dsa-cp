# Problem: Reverse String Prefix | Source: LC | Pattern: Sliding Window & Two Pointers / Single-Sequence Two Pointers
# Solved: 2026-12-25 | Confidence: 2 | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# 1st approach: Use a while loop to reverse the first k characters and append the rest of the string.
# 2nd approach: Use slicing to reverse the first k characters and concatenate with the rest of the string.
# 3rd approach: Use two pointers to reverse the first k characters in place.
# 
# Complexity: O(...) time, O(...) space
# 1st approach: O(k) time, O(k) space
# 2nd approach: O(k) time, O(k) space
# 3rd approach: O(k) time, O(k) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def reversePrefix(self, s: str, k: int) -> str:

        # 1st approach
        # j = k-1
        # t = ""

        # while j >= 0:
        #     t += s[j]
        #     j -= 1

        # for i in range(k, len(s)):
        #     t += s[i]

        # return t

        # 2nd approach
        # return s[:k][::-1] + s[k:]

        # 3rd approach
        i = 0
        j = k-1
        ch = list(s)

        while i < j:
            ch[i], ch[j] = ch[j], ch[i]
            i += 1
            j -= 1
        
        return ''.join(ch)
        
