# Problem: Longest Consecutive Sequence | Source: LC | Pattern: hash set
# Solved: 2026-12-20 | Confidence: 3(forgot why we use a hash set, longest inside while loop) | Time: 5min
#
# MY INSIGHT (my words, 1-2 lines):
# brute force: sort and check consecutive(arr[i+1] == arr[i]+1) and keep track of longest
# optimal: hash set and check for start of sequence(i-1 not in seen) and use while loop
#
# Complexity: O(...) time, O(...) space
# brute: O(nlogn) time, O(1) space
# optimal: O(n) time, O(n) space
#
# My points to review:
# count remeber the (i-1) approach to find the start of sequence, and use while loop to count the length of sequence
# 
# REMEMBER (added after review):
# - Why hash set: O(1) `in` checks for "is this the start?" (`x-1 not in seen`)
#   and O(1) `+1` walk, so no sort → O(n) instead of O(n log n); duplicates vanish.
# - Only start counting at a sequence head: `i-1 not in seen`. Without that
#   check the while restarts mid-run and it is no longer O(n).
# - Count with `i+curr` (or `i+=1`) inside the while — but if you use `i+=1`
#   you lose the head, so keep a separate `cur` for the loop variable.
# - Name the set `seen`, not `hash` — `hash` shadows the builtin.


class Solution:
    def longestConsecutive(self, arr) -> int:
        if not arr:
            return 0
        
        # brute:
        # arr.sort()
        # longest = 1
        # curr = 1
        # n = len(arr)

        # for i in range(n-1):
        #     if arr[i+1] == arr[i] + 1:
        #         curr += 1
        #         longest = max(longest, curr)
        #     elif arr[i+1] == arr[i]:
        #         continue
        #     else:
        #         curr = 1


        # optimal:
        seen = set(arr)
        longest = 1
        for i in seen:
            if (i-1) not in seen:
                curr = 1
                while (i+curr) in seen:  # or `i += 1` with a separate `cur`
                    curr += 1
                longest = max(longest, curr)
            
        return longest





if __name__ == "__main__":
    s = Solution()
    print(s.longestConsecutive([100, 4, 200, 1, 3, 2]))  # 4
    print(s.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # 9
    print(s.longestConsecutive([]))  # 0
