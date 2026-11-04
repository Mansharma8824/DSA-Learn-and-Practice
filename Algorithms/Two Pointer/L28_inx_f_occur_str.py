"""
28. Find the Index of the First Occurrence in a String

Given two strings needle and haystack, 
return the index of the first occurrence of needle in haystack, 
or -1 if needle is not part of haystack.

 
Example 1:

Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
Example 2:

Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1."""


def strStr(haystack, needle):
    slow = 0
    fast = 0
    while slow < len(haystack) and fast < len(needle):
        if needle[fast] == haystack[slow]:
            fast +=1
            return slow
        else:
            fast = 0
        slow +=1
        
print(strStr("Leetcode", "Leeto"))