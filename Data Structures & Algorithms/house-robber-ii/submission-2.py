class Solution:
    def rob(self, nums: List[int]) -> int:

        result = 0

        dp_1 = 0
        dp_2 = 0

        if len(nums) < 2:
            return nums[0]
        
        for i in range(len(nums) - 1):
            dp_1, dp_2 = dp_2, max(dp_1 + nums[i], dp_2)
        
        result = max(dp_2, result)
        dp_1, dp_2 = 0,0
        
        for i in range(1, len(nums)):
            dp_1, dp_2 = dp_2, max(dp_1 + nums[i], dp_2)
        
        result = max(dp_2, result)

        return result
        
        
            