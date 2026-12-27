# Problem: Distinct Numbers | Source: CSES | Pattern: sorting
# Solved: 2026-12-27 | Confidence: 3(use sorting, all tes cases passed) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# brute: O(n^2) time and O(n) space - make an array for storing distinct numbers and for each number in arr, check if its already in distinct array, if not then add in distinct. return len of distinct.
# optimal : O(nlogn) time and O(1) space - keep cnt = 1(for the 1st elemnet) and sort the array and then iterate through array(range(1,n)) and increase count only if current element is not equal to previous element. retrun count.
#
# Complexity: O(nlogn) time and O(1) space
#
# REMEMBER (added after review):
# - Sort-based answer is O(n log n) time, O(1) extra space (in-place sort). A
#   `set()` is O(n) average time, O(n) space — strictly better time; both pass at
#   n <= 2e5. Know both and the trade-off.
# - `i == 0 or arr[i] != arr[i-1]` — the guard is mandatory. Without it, `arr[-1]`
#   wraps to the LAST element on the first iteration (Python negative indexing).
#   After sorting, `arr[-1] == arr[0]` only when EVERY element is equal, and then
#   the first element is skipped: `[5, 5, 5]` -> 0 instead of 1. Silent WA, no
#   exception. `[5, 1, 5]` is safe (sorts to [1,5,5], first != last).
# - Input: the n numbers are on ONE line on CSES 1621, so `input().split()` works.
#   It breaks if the data wraps lines. Robust: `data = sys.stdin.buffer.read().split()`.
# - Brute O(n^2) is the `x not in list` scan — the fix is a hash set, not a smarter
#   scan. `in` on a list is the same trap as `in` on a str.

import sys
input = sys.stdin.readline

def distinct(n, arr):
    # d = []
    # for i in arr:
    #     if i not in d:
    #         d.append(i)
    # return len(d)

    cnt = 0
    arr.sort()  # O(nlogn) time
    for i in range(n):
        if i == 0 or arr[i] != arr[i-1]:
            cnt += 1
    return cnt

    # return len(set(arr))

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(distinct(n, arr))
