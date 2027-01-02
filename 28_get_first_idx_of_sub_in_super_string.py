"""
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/description/

28. Find the Index of the First Occurrence in a String
Easy
Topics
premium lock iconCompanies

Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.

 

Example 1:

Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.

Example 2:

Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.

 

Constraints:

    1 <= haystack.length, needle.length <= 104
    haystack and needle consist of only lowercase English characters.



"""


"""
Discussion:
Moh and Milan Mohbhang.
As soon as i encounter first luck, moh utpanns and we stay in continuum.
Either we get the thing or mohbhang happens.

Ok above idea fails on ("mississippi","issip") case, because of overlap/intersection of pratibimba.

Mohbhang in those cases is too late for us to restart.

"isisisisisisisisippppppp", "isisip"

It seemed that a rematch is necessary if we don't have to maintain a good memory spread and complex code for 
multi-thread like comparison...
And since string comparison itself breaks on first mismatch, so on each idx we can dare this full match.

More rigourous logic why this is best:
    1. From each idx, we have to compare no matter what and break.
    2. String comparison does the same in exact first mismatch then stop so equally efficient
    3. Thus, string comparison from each idx is enough.
"""

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        haystack_size=len(haystack)
        needle_size=len(needle)

        if haystack_size<needle_size:
            return -1
        elif haystack_size==needle_size:
            return 0 if haystack==needle else -1

        for idx,akshar in enumerate(haystack):
            if haystack_size-idx-1+1 < needle_size: #+1 to include idx
                break
            if haystack[idx:idx+needle_size] == needle:
                return idx
        return -1

print(Solution().strStr('abc','c'))
print(Solution().strStr("mississippi","issip"))
                
                































