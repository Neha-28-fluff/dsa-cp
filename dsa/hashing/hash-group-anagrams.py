# Problem: Group Anagrams | Source: LC | Pattern: hashing / key by sorted/count
# Solved: 2026-12-27 | Confidence: 3 (forgot the format of setdefault) | Time: 5 min
#
# MY INSIGHT (my words, 1-2 lines):
# create a key for each string by sorting its characters and use that key to group anagrams together in a dictionary.
#
# my point to remember:
# remember to use ''.join() to convert the sorted list of characters back to a string to use as a key in the dictionary.
# use setdefault() to simplify the code for adding to the dictionary.

# Complexity: O(N * M log M) time, O(N * M) space
# where N is the number of strings and M is the average length of the strings.
#
# REMEMBER (added after review):
# - ...


class Solution:
    def anagram(self, s, t):
        if len(s) != len(t):
            return False 
        d = {}
        for i in s:
            d[i] = d.get(i, 0) + 1
        for i in t:
            d[i] = d.get(i, 0) - 1
        for key, val in d.items():
            if val != 0:
                return False
        return True

    def groupAnagrams(self, strs):
        d = {}
        for i in strs:
            key = ''.join(sorted(i)) # sorted gives a list
            # can use this for following lines: d.setdefault(key, []).append(i)
            if key not in d:
                d[key] = [i]
            else:
                d[key].append(i)
        return list(d.values())
