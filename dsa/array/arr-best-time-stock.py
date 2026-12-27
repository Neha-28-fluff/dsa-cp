# Problem: Best Time to Buy and Sell Stock | Source: LC | Pattern: running min
# Solved: 2026-12-27 | Confidence: 5(keep track of min price and max profit) | Time: 1 min 30 sec
#
# MY INSIGHT (my words, 1-2 lines):
# brute force: check all pairs of prices, find max profit
# optimal: keep track of min price and max profit while iterating through prices
#
# Complexity: O(...) time, O(...) space
# brute force: O(n^2) time, O(1) space
# optimal: O(n) time, O(1) space
#
# My points to review:
# - profit starts with 0, if no profit can be made, return 0
# - for max int and min int use float('inf') and float('-inf') respectively
# - while calculating profit , use max function to get the max profit so far
#
# REMEMBER (added after review):
# - Order inside the loop: `min_p = min(min_p, i)` FIRST, then
#   `profit = max(profit, i - min_p)`. Min-first makes the invariant obvious: you
#   only ever sell on a day after the buy price has been seen.
# - `profit = 0` encodes "skip the trade", so no empty/single-element case is needed.
# - `float('inf')` is fine as the sentinel, but `prices[0]` is simpler and still
#   works if someone later passes `[]` (LeetCode guarantees n >= 1).
# - One pass, one piece of state: the DP collapses because today's best sell
#   depends only on the minimum price seen so far, not on past profits.
# - This is the "running min" template: same shape as Kadane but with min/max
#   swapped. If you can state that, you can rebuild it cold.


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_p = prices[0]
        profit = 0
        for i in prices:
            min_p = min(min_p, i)
            profit = max(profit, (i - min_p))
        return profit


if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))  # 5
    print(s.maxProfit([7, 6, 4, 3, 1]))     # 0
