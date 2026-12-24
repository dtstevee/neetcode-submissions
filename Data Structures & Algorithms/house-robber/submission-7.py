class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) <= 1:
            return nums[0]
            
        dp_1 = nums[0]
        dp_2 = max(nums[0],nums[1])

        for i in range(2,len(nums)):
            temp_dp = max(dp_1 + nums[i], dp_2)
            dp_1 = dp_2
            dp_2 = temp_dp
        
        return dp_2