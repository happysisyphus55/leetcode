# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

from bisect import bisect_left

class Solution:
    def firstBadVersion(self, n: int) -> int:
        idx = bisect_left(range(1,n+1),True,key=isBadVersion)
        return idx + 1
        