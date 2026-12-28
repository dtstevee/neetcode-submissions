class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        cur_max = cur_min = result = nums[0]

        for i in range(1, len(nums)):
            temp_1 = cur_max * nums[i]
            temp_2 = cur_min * nums[i]

            cur_max = max(temp_1, temp_2, nums[i])
            cur_min = min(temp_1, temp_2, nums[i])
            result = max(cur_max, result)
        
        return result