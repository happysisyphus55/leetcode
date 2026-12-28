import re 


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_normalized = re.sub(r'[^a-z0-9]', '', s.lower())
        left_ptr = 0 
        right_ptr = len(s_normalized) - 1

        while left_ptr < right_ptr: 
            #i.e it does not cross and check
            if s_normalized[left_ptr] != s_normalized[right_ptr]:
                return False
            else:
                left_ptr+=1
                right_ptr-=1

        return True  
        