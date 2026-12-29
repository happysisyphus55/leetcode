class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # core idea: after sorting the array , we can fix one number and then search for the other two using the 2 pointer technique 

        # why sorting ?
        # 1. lets us skip duplicates easily 
        # 2. ensures that moving the left or right pointer will increase or decrease the sum in a predictable way 

        res = []
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break 

            if i > 0 and a == nums[i-1]:
                continue 

            left, right = i + 1, len(nums) - 1
            while left < right:
                threeSum = a + nums[left] + nums[right]
                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    res.append([a,nums[left],nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        
        return res 