# Problem: Daily Temperatures | Source: LC | Pattern: monotonic stack
# Solved: 2026-12-27 | Confidence: 3 | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute: use nested loops and use j-i when warmer day found
# optimal: pop when cur temp is warmer(greater) than stack top temp 
# use a monotonic dec stack to store indices and pop when warmer day found using while loop, while condition -> keep popping until current temp is warmer than stack top temp, then store the difference in ans array
#
# Complexity: O(...) time, O(...) space
# brute: O(n^2) time, O(n) space
# optimal: O(n) time, O(n) space
#
# REMEMBER (added after review):
# - use decresaing monotonic stack to store indices of temperatures, and pop when current temperature is greater than the temperature at the index stored at the top of the stack


class Solution:
    def dailyTemperatures(self, temp):
        n = len(temp)
        ans = [0]*n

        # brute
        # for i in range(n):
        #     for j in range(i+1, n):
        #         if temp[i] < temp[j]:
        #             ans[i] = j-i
        #             break

        # optimal
        stk = []
        for i in range(n):
            while stk and temp[i] > temp[stk[-1]]:
                prev = stk.pop()
                ans[prev] = i - prev
            stk.append(i)

        return ans
