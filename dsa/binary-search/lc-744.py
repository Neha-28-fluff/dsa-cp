# Problem: Find Smallest Letter Greater Than Target | Source: LC | Pattern: Binary Search / Binary Search
# Solved: 2027-01-02 | Confidence: 2(couldnt think of letters[l%len(letters)]) | Time: 10 min
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...

class Solution:
    def nextGreatestLetter(self, letters, target: str) -> str:
        l=0
        h = len(letters)-1
        while l<=h:
            m = l+(h-l)//2
            if letters[m] > target:
                h = m-1
            else:
                l = m+1
                
        return letters[l%len(letters)]
