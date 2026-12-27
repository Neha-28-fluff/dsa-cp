# Problem: Majority Element II | Source: LC 229 | Pattern: Boyer-Moore
# Solved: 2026-12-27 | Confidence: 3(confused about the loop ladder and count function) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
#  brute: use dict to count occurrences of each number, then check which numbers have counts greater than n/3
# Boyer-Moore Voting Algorithm: for optimal solution, we can have at most 2 majority elements (more than n/3). So we can keep track of 2 candidates and their counts. If the current number matches one of the candidates, we increment its count. If the count of a candidate is 0, we replace it with the current number and set its count to 1. If the current number doesn't match any candidate and both counts are non-zero, we decrement both counts. After processing all numbers, we need to verify if the candidates are indeed majority elements by counting their occurrences in the original array.
#
# Complexity: O(...) time, O(...) space
# brute: O(n) time, O(n) space
# optimal: O(n) time, O(1) space (no dict used for counting, only 2 counters and 2 candidate variables)
#
# My points to review:
#  we want ceiling of n/3, so we can use (n//3) + 1 to get the threshold for majority elements if using >= and we want to use > for the count check. (n//3) + 1 is the same as ceil(n/3) for positive integers.
# - brute - remember to use dict.get(key, default) to avoid KeyError when key not present in dict
# - Boyer-Moore Voting Algorithm: for optimal solution, also use nums.count(candidate) to verify if the candidate is indeed a majority element after processing all numbers.
# remeber 5 cases including else (in which both counts dec by 1) and use .count()
# Remember this condition priority
# For Boyer-Moore Voting Algorithm (n/3), always follow this order:
# 1. Check whether the element matches candidate 1.
# 2. Check whether the element matches candidate 2.
# 3. Check whether candidate 1's count is zero.
# 4. Check whether candidate 2's count is zero.
# 5. Otherwise, decrement both counts.
# 
# REMEMBER (added after review):
# - At most TWO values can appear > n/3 times, so two candidates are enough.
# - Boyer-Moore only *proposes* candidates; the count verification at the end is mandatory.
# - `> n//3` is correct (floor). It is equivalent to `>= (n//3) + 1`.
# - Edge cases checked: [], [1], [1,2], [3,2,3], [1,1,1,3,3,2,2,2], negatives.

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        # brute
        # h = {}
        # ans = []

        # for i in nums:
        #     h[i] = h.get(i, 0) + 1

        # n = len(nums)
        # target = (n//3) + 1
        # for key, val in h.items():
        #     if val >= target:
        #         ans.append(key)

        # return ans

        # optimal
        ans = []

        cnt1 = cnt2 = 0
        num1 = num2 = None

        for i in nums:
            if i == num1:
                cnt1 += 1
            elif i == num2:
                cnt2 += 1
            elif cnt1 == 0:
                num1 = i
                cnt1 = 1
            elif cnt2 == 0:
                num2 = i
                cnt2 = 1
            else:
                cnt1 -= 1
                cnt2 -= 1


        n = len(nums)
        if nums.count(num1) > n//3:
            ans.append(num1)
        if nums.count(num2) > n//3:
            ans.append(num2)
        return ans