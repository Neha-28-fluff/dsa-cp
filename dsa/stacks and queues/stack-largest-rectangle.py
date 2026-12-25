# Problem: Largest Rectangle in Histogram | Source: LC | Pattern: monotonic stack
# Solved: 2026-12-23 | Confidence: 1(forgot the approach(pop when cur is smaller), l if(l=stk[-1]) else thing and (n+1) range and height = h[top] and appending to stck) | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - find the start and end of each bar (continuous) and calculate the area (width = end-start-1, height = bar height)
# In your brute-force approach, for every bar h[i], you find:
# - Nearest Smaller Element to the Left (NSL).
# - Nearest Smaller Element to the Right (NSR).
# Why? Because these two smaller bars determine the boundaries of the rectangle.
# optimal - For every bar, find the nearest smaller element on the left (NSL) and right (NSR)
# - Stack: Monotonic increasing (stores indices).
# - Pop when stk and h[stk[-1]] > h[i]. - pop when cur bar is smaller than top
# - Popped index = current bar.
# - Right boundary = i.
# - Left boundary = new stack top (-1 if empty).
# - Width = right boundary - left boundary - 1. (-1 because we don't include the boundaries themselves)
# `n + 1` adds a final imaginary smaller bar to force-pop all remaining stack elements and calculate their areas.
# - height = h[popped top], width = right boundary - left boundary - 1
#
# Complexity: O(...) time, O(...) space
# brute - O(n^2) time, O(1) space
# optimal - O(n) time, O(n) space
#
# REMEMBER (added after review):
# - monotonic increasing stack of indices; pop when current bar is smaller (i==n sentinel forces flush)
# - loop i in range(n+1) so the n+1 pass clears remaining bars
# - popped height = h[top], left = stk[-1] if stk else -1, right = i, width = right-left-1
# - only append i when i < n


class Solution:
    def largestRectangleArea(self, h) -> int:
        ans = 0
        n = len(h)

        # brute
        # for i in range(n):
        #     j = i-1
        #     while j >= 0 and h[j] >= h[i]: 
        #         j -= 1 
        #     k = i+1
        #     while k < n and h[k] >= h[i]:
        #         k += 1
        #     width = k-j-1
        #     ans = max(ans, h[i]*width)


        # optimal
        stk = []
        for i in range(n+1):
            while stk and (i==n or h[stk[-1]] > h[i]):
                top = stk.pop()
                r = i
                if stk:
                    l = stk[-1]
                else:
                    l = -1
                w = r-l-1
                ans = max(ans, h[top]*w)
            
            if i < n:
                stk.append(i)

        return ans

        

