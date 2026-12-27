# Problem: Min Stack | Source: LC | Pattern: design
# Solved: 2026-12-27  | Confidence: 4(add when top is less than val) | Time: 3 min

# MY INSIGHT (my words, 1-2 lines):
# use 2 stacks, one normal stack, one for minimums.
# for minimum stack, push the value if it is less than or equal to top or min stack is empty. pop if top is equal to pop of normal MinStack

# Complexity: O(1) time, O(n) space

# my points to review:
# - forgot about fact that 2 stacks to be used, one for normal stack and one for minimums.
# - forgot that for pushing,use append cuz we are simulating using list as stack.
# - again forgot to use append for push

# REMEMBER (added after review):
# - Invariant: `min_stk` is the running min at each **record low**, not a mirror
#   of `stk`. Push when `val <= min_stk[-1]` (i.e. `>=` from the top's view).
# - `>=` not `>`: duplicates must be stored. With `>`, `push(0), push(0), pop()`
#   leaves `stk=[0]` but `min_stk=[]` -> `getMin()` raises IndexError. The two
#   stacks **desync**.
# - `pop` must compare the *popped* value against `min_stk[-1]`, not the new top.
# - One variable (`self.min`) fails because min is not invertible: after pop you
#   cannot restore the previous min. That is why history is stored.
# - Space: the pair version still stores n entries — one stack of
#   `(value, min_so_far)` pairs is O(n) entries in a single list, not O(1).

class MinStack:

    def __init__(self):
        self.stk = []
        self.min_stk = []

    def push(self, value: int) -> None:
        self.stk.append(value)  

        if not self.min_stk or self.min_stk[-1] >= value:
            self.min_stk.append(value)       

    def pop(self) -> None:
        val = self.stk.pop()
        if val == self.min_stk[-1]:
            self.min_stk.pop()

    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        return self.min_stk[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()