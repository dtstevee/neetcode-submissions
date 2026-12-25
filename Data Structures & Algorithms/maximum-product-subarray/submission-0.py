class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp[i] should save the max and min product
        
        dp_max = [0] * len(nums)
        dp_min = [0] * len(nums)
        
        dp_max[0], dp_min[0] = nums[0], nums[0]
        
        for i in range(1, len(nums)):
            temp_1 = nums[i] * dp_max[i - 1]
            temp_2 = nums[i] * dp_min[i - 1]
            dp_max[i] = max(nums[i], temp_1, temp_2)
            dp_min[i] = min(nums[i], temp_1, temp_2)
        
        return max(dp_max)