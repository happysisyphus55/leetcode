class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0 
        right = len(numbers) - 1

        while left < right:
            result = numbers[left] + numbers[right]
            if result == target:
                return [left+1,right+1]
            elif result > target:
                right -= 1
                continue 
            else:
                left += 1
                continue 

        