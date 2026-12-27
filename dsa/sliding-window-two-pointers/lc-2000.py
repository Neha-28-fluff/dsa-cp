# Problem: Reverse Prefix of Word | Source: LC | Pattern: Sliding Window & Two Pointers / Single-Sequence Two Pointers
# Solved: 2026-12-26 | Confidence: 3 | Time: 15 min
#
# MY INSIGHT (my words, 1-2 lines):
# slice the string up to the first occurrence of the character, reverse that slice, and concatenate it with the rest of the string.
# two pointers approach can also be used to reverse the prefix in place.
# 
# Complexity: O(...) time, O(...) space
# slice and reverse approach: O(n) time, O(n) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        # idx = word.find(ch)
        # if idx != -1:
        #     return word[:idx+1][::-1] + word[idx+1:]
        # return word
    
        idx = -1
        n = len(word)
        for i in range(n):
            if word[i] == ch:
                idx = i
                break

        if idx == -1:
            return word

        i = 0
        j = idx
        res = list(word)

        while i <= j:
            res[i], res[j] = res[j], res[i]
            i += 1
            j -= 1

        return ''.join(res)
