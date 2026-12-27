# Problem: Flip Square Submatrix Vertically | Source: LC | Pattern: Sliding Window & Two Pointers / Single-Sequence Two Pointers
# Solved: 2026-12-26 | Confidence: 3 | Time: 15 min
# 
# MY INSIGHT (my words, 1-2 lines):
# defune the x_end, y_end, and y_start, then use two while loops to swap the elements in the submatrix vertically.
# 
# Complexity: O(...) time, O(...) space
# O(k^2) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def reverseSubmatrix(self, grid, x: int, y: int, k: int):
        x_end = x+k-1
        y_end = y+k-1
        y_start = y
        while x <= x_end:
            while y_start <= y_end:
                grid[x][y_start], grid[x_end][y_start] = grid[x_end][y_start], grid[x][y_start]
                y_start += 1
            y_start = y
            x += 1
            x_end -= 1
        return grid

        

