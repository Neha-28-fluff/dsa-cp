# Problem: Valid Parentheses | Source: LC | Pattern: stack matching
# Solved: 2026-12-20 | Confidence: 4 | Time: 3 min
#
# MY INSIGHT (my words, 1-2 lines):
# use stack - store opening brackets and pop when closing brackets are found. if stack empty when encountered closing brackets (cuz no corresponding opening bracket) or stack not empty at end, then return false
# while loop used then start with i = 0 and condition being i < n, inc i at end of one iteration.
# stk.pop() not separately stored in a variable, but used directly in the if condition. if stack empty, then pop() not called (short-circuiting of or)
#
# Complexity: O(n) time, O(n) space
#
# My points to review:
# - use list for checking membership of opening and closing brackets, instead of using a dict for both opening and closing brackets. (dict used only for mapping opening to closing brackets) -> i remembered this but still for review
# 
# REMEMBER (added after review):
# in on a str is substring search, not membership
#    ""    in "([{"   # True  ← empty string is a substring of everything
#    "(["  in "([{"   # True  ← substring!
#    "(["  in ("(", "[", "{")   # False
# - `stk.pop()` on an empty list raises **IndexError**, it does not return False.
#   Guard first: `if not stk or d[stk.pop()] != s[i]:` — `or` short-circuits, so
#   the pop never runs when the stack is empty.
# - Stack answers "is the most recent unclosed opener the right type?". A counter
#   only knows depth, so it happily accepts "(]" and "([)]".
# - Tail can be `return not stk`.
 
def isValid(s: str) -> bool:
    i = 0
    d = {"(":")", "{":"}", "[":"]"}
    stk = []
    while i < len(s):
        if s[i] in ["(", "{", "["]:
            stk.append(s[i])
        elif s[i] in [")", "}", "]"]:
            if not stk or d[stk.pop()] != s[i]:
                return False
        i += 1
    if stk:
        return False
    return True