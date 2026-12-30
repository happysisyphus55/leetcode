class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0 
        right = 0

        substrLen = 0

        while right < len(s):
            if s[right] not in s[left:right]:
                right += 1
                substrLen = max(substrLen,right-left)
            else:
                left += 1

        
        return substrLen
        