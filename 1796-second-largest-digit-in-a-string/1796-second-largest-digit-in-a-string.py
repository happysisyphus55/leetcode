class Solution:
    def secondHighest(self, s: str) -> int:
        # instead of just getting the list, getting unique_digits to prevent it not breaking , and if its length < 2 , then not exist 

        unique_digits = sorted({int(c) for c in s if c.isdigit()}, reverse=True)

        if len(unique_digits) < 2:
            return -1
        
        return unique_digits[1]


        