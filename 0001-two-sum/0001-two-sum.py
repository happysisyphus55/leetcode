class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for k in range(len(nums)):
            diff = target - nums[k]
            if diff not in seen:
                seen[nums[k]] = k
            else:
                return [seen[diff],k]

        