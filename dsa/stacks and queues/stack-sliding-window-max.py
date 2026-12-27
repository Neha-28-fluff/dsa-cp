# Problem: Sliding Window Maximum | Source: LC | Pattern: Stacks & Queues / monotonic deque
# Solved: 2026-12-27 | Confidence: 1(forgot it was deque ques;forgot the conditions for popleft, dq stores indices) | Time: 20 min
#
#   rom collections import deque
#    dq = deque()
#    dq.append(x)      # push right
#    dq.appendleft(x)  # push left
#    dq.pop()          # pop right
#    dq.popleft()      # pop left
#    dq[0]             # front (left)
#    dq[-1]            # back (right)
#    dq[0]             # peek front
#    dq[-1]            # peek back
#    len(dq)           # size
# 
# MY INSIGHT (my words, 1-2 lines):
# brute: for every window, check if the 1st element of previous window is the cur_max (nums[r-k] == cur_max), if yes, then update cur_max (max(nums[r-k+1:r+1])) by taking max of elements in the new window, else cur_max = max(cur_max, new_ele)
# optimal: Use a deque to maintain a decreasing order of elements in the current window. The front of the deque will always be the maximum element in the current window.
# popleft() from the deque if the leftmost element is out of the current window (i.e., dq and dq[0] <= i-k). 
# While adding a new element, pop elements from the back of the deque if the new element is larger than the elements at the back, as they will never be needed again.
# The front of the deque will always give the maximum for the current window.
# Before index k-1, the window is incomplete. From index k-1 onwards, every new element completes a new sliding window.

# Complexity: O(...) time, O(...) space
#  brute: O(n*k) time, O(k) space
#  optimal: O(n) time, O(k) space
#
# REMEMBER (added after review):
# decreasing monotonic deque: dq stores indices, not values -> compare nums[dq[-1]], answer is nums[dq[0]]
# - this is a monotonic deque problem (not heap / not plain sliding window)
# - dq stores indices, not values -> compare nums[dq[-1]], answer is nums[dq[0]]
# - popleft when dq[0] <= i-k (out of window); pop back while nums[dq[-1]] < nums[i]
# - append answer only once i >= k-1


from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k: int):
        n = len(nums)
        ans = []

        # brute
        # cur_max = max(nums[:k])
        # ans.append(cur_max)

        # for r in range(k, n):
        #     if nums[r-k] == cur_max:
        #         cur_max = max(nums[r-k+1:r+1])
        #     else:
        #         cur_max = max(cur_max, nums[r])
        #     ans.append(cur_max)


        # optimal
        dq = deque()
        for i in range(n):
            if dq and dq[0] <= i-k:
                dq.popleft()
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()
            dq.append(i)
            if i >= k-1:
                ans.append(nums[dq[0]])
        return ans
