class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # instead of moving pointers inward , we achiee the exact same goal in 2 linear passes using a output array itself to store intermediate products , along with 2 running product variables -> prefix and postfix 

        result = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            result[i] = prefix 
            prefix *= nums[i]

        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            result[i] *= postfix 
            postfix *= nums[i]

        return result         