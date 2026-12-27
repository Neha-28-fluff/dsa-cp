# Problem: Maximum Length Substring With Two Occurrences | Source: LC | Pattern: Sliding Window & Two Pointers / Variable-Size Sliding Window
# Solved: 2026-12-27 | Confidence: 3(forgot the adding is before checking) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - for every start i, extend j until some character appears 3 times; track max length.
# optimal - Use a sliding window of variable size. Maintain a hashmap to count the occurrences of characters in the current window. If any character occurs more than twice, shrink the window from the left until all characters occur at most twice. Keep track of the maximum length of the valid window.

# Complexity: O(...) time, O(...) space
# brute - O(n * 52) = O(n) time for lowercase letters (window can have each of 26 chars at most twice), O(1) space
# optimal - O(n) time, O(1) space (since the hashmap will have at most 26 entries for lowercase letters)
#
# REMEMBER (added after review):
# - ...


class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        # brute
        # n = len(s)
        # ans = 0
        # for i in range(n):
        #     h_map = {}            
        #     for j in range(i, n):
        #         h_map[s[j]] = h_map.get(s[j], 0) + 1
        #         if h_map[s[j]] > 2:
        #             break                         
        #         ans = max(ans, j-i+1) 
        
        # optimal
        h_map = {}
        l = 0
        ans = 0
        n = len(s)
        for r in range(n):
            h_map[s[r]] = h_map.get(s[r], 0) + 1
            while h_map[s[r]] > 2:
                if h_map[s[l]] > 0:
                    h_map[s[l]] -= 1
                l += 1
            ans = max(ans, r-l+1)
        return ans 