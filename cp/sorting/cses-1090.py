# Problem: Ferris Wheel | Source: CSES | Pattern: CP / greedy + two pointers
# Solved: 2026-12-27 | Confidence: 3 | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# intuition: sort the array and use two pointers, one at the start and one at the end. If the sum of the two elements is less than or equal to x, move both pointers inward (i.e., pair them). If not, move only the end pointer inward (i.e., the heavier person goes alone). Count how many people are left unpaired using (n - i) where i is the index of the first unpaired person.person.
# 
# Complexity: O(...) time, O(...) space
# O(nlogn) time for sorting and O(1) space for two pointers.
#
# REMEMBER (added after review):
# 


import sys
input = sys.stdin.readline

def ferris_wheel(n, x, arr):
    arr.sort()
    i = 0
    j = len(arr) - 1
    while i < j:
        if arr[i] + arr[j] <= x:
            i += 1
        j-=1
    return n-i


if __name__ == "__main__":
    n, x = map(int, input().split())
    arr = list(map(int, input().split()))
    print(ferris_wheel(n, x, arr))
