class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        has = {}
        for i, num in enumerate(nums):
            compliment = target - num 
            if compliment in has:
                return [has[compliment], i]
            has[nums[i]] = i
        return []
            
        