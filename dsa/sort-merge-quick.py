# Problem: Merge Sort + Quick Sort (implement) | Source: A2Z | Pattern: divide & conquer
# Solved: 2026-12-27 | Confidence: 3(knew the approach but needed to implement it correctly) | Time: 20 min
#
# MY INSIGHT (my words, 1-2 lines):
# merge sort: divide the array into halves recursively until we reach arrays of size 1, then merge them back together in sorted order.
# quick sort: choose a pivot element and partition the array around it, then recursively sort the sub-arrays.
#
# Complexity: O(...) time, O(...) space
# merge sort: O(n log n) time, O(n) space (due to temporary arrays)
# quick sort: O(n log n) time on average, O(n^2) worst case, O(log n) space (due to recursion stack)
#
# my points to remember:
# merge sort: stable sort, good for linked lists, requires extra space for merging; 2 functions: merge(l, m, r, arr) and merge_divide(l, r, arr); mid = l + (r-l)//2
# quick sort: in-place sort, not stable, good for arrays; choose pivot wisely to avoid worst-case; partitioning can be done in various ways (Lomuto, Hoare); 2 functions: partition(arr, low, high) and quick_sort_divide(low, high, arr); in partition, we can use the last element as pivot and rearrange elements such that those less than pivot come before it and those greater come after it and at end place pivot in its correct position by swaping high and i+1, then return i+1 as pivot index.
# 
# REMEMBER (added after review):
# - Base case for index-range recursion is `l >= r`, NEVER `len(arr) <= 1`:
#   the array never shrinks, so len(arr) stays > 1 forever -> RecursionError.
# - Lomuto with last-element pivot + `<=` degrades to O(n^2) on sorted or
#   all-equal input (pivot lands at high, left gets n-1). Random/mid pivot fixes it.


def merge(arr, l, m, r):
    n_l = m-l+1
    n_r = r-m # r-(m+1)+1

    left_arr = [0]*n_l
    right_arr = [0]*n_r

    for i in range(n_l):
        left_arr[i] = arr[l+i]
    for j in range(n_r):
        right_arr[j] = arr[m+1+j]

    i = 0
    j = 0
    idx = l

    while i < n_l and j < n_r:
        if left_arr[i] <= right_arr[j]:
            arr[idx] = left_arr[i]
            i += 1
        else:
            arr[idx] = right_arr[j]
            j += 1
        idx += 1

    while i < n_l:
        arr[idx] = left_arr[i]
        i += 1
        idx += 1

    while j < n_r:
        arr[idx] = right_arr[j]
        j += 1
        idx += 1

def merge_divide(arr, l, r):
    if l >= r:
        return
    mid = l + (r - l) // 2
    merge_divide(arr, l, mid)
    merge_divide(arr, mid+1, r)
    merge(arr, l, mid, r)

def merge_sort(arr):
    merge_divide(arr, 0, len(arr)-1)
    return arr
    

def quick_sort(arr):
    quick_sort_divide(arr, 0, len(arr)-1)
    return arr

def quick_sort_divide(arr, low, high):
    if low >= high:
        return
    pivot_index = partition(arr, low, high)
    quick_sort_divide(arr, low, pivot_index-1)
    quick_sort_divide(arr, pivot_index+1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1


if __name__ == "__main__":
    print(merge_sort([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]
    print(merge_sort([]))                    # []
    print(merge_sort([1]))                   # [1]

    print(quick_sort([5, 2, 9, 1, 5, 6]))    # [1, 2, 5, 5, 6, 9]
    print(quick_sort([]))                    # []
    print(quick_sort([1]))                   # [1]
