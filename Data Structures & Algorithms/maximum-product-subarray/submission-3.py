class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp[i] should save the max and min product

        max_product = 0
        
        cur_max, cur_min = nums[0], nums[0]

        if len(nums) <= 1:
            return nums[-1]
        
        for i in range(1, len(nums)):
            temp_1 = nums[i] * cur_max
            temp_2 = nums[i] * cur_min
            cur_max = max(nums[i], temp_1, temp_2)
            cur_min = min(nums[i], temp_1, temp_2)
            max_product = max(max_product, cur_max)
        
        return max_product