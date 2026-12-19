# Problem: Set Matrix Zeroes | Source: LC | Pattern: arrays / in-place markers
# Solved: 2026-12-19 | Confidence: 3 | Time:30 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute - 2 nested loops to find which cell is zero, then if cell is zero, mark the corresponding row and column using 2 loops as "." and finally separately using 2 more nested loops to set the corresponding row and column to zero.
# better - Use two boolean arrays to keep track of which rows and columns need to be zeroed out.
# optimal - Use the first row and first column of the matrix itself as the boolean arrays. first check if the first row and first column need to be zeroed out, then use the rest of the matrix to mark which rows and columns need to be zeroed out. Finally, zero out the marked rows and columns, and handle the first row and first column separately.
#
# Complexity: O(...) time, O(...) space
# brute - O(n^2 * m^2) time, O(1) space
# better - O(n * m) time, O(n + m) space
# optimal - O(n * m) time, O(1) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    def setZeroes(self, mat) -> None:
        
        r = len(mat) 
        c = len(mat[0])

        # brute
        # for i in range(r):
        #     for j in range(c):
        #         if mat[i][j] == 0:
        #             for k in range(c):
        #                 if mat[i][k] != 0:
        #                     mat[i][k] = "."
        #             for k in range(r):
        #                 if mat[k][j] != 0:
        #                     mat[k][j] = "."


        # for i in range(r):
        #     for j in range(c):
        #         if mat[i][j] == ".":
        #             mat[i][j] = 0

        # better
        # row = [0]*r
        # col = [0]*c
        # for i in range(r):
        #     for j in range(c):
        #         if mat[i][j] == 0:
        #             row[i] = 1
        #             col[j] = 1

        # for i in range(r):
        #     if row[i] == 1:
        #         for j in range(c):
        #             mat[i][j] = 0
        
        # for i in range(c):
        #     if col[i] == 1:
        #         for j in range(r):
        #             mat[j][i] = 0

        # optimal 
        row_0 = False
        col_0 = False
        
        for i in range(c):
            if mat[0][i] == 0:
                row_0 =True

        for j in range(r):
            if mat[j][0] == 0:
                col_0 = True

        for i in range(1, r):
            for j in range(1, c):
                if mat[i][j] == 0:
                    mat[i][0] = 0
                    mat[0][j] = 0

        for i in range(1, r):
            for j in range(1, c):
                if mat[i][0] == 0 or mat[0][j] == 0:
                    mat[i][j] = 0

        if row_0:
            for i in range(c):
                mat[0][i] = 0
        
        if col_0:
            for i in range(r):
                mat[i][0] = 0