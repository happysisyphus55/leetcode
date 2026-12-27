class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = ''.join(sorted([ch for ch in s if not ch.isspace()]))
        t1 = ''.join(sorted([ch for ch in t if not t.isspace()]))
        return s1 == t1
        