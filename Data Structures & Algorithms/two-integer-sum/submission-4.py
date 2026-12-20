class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        
        for i,x in enumerate(nums):
            lookup = target - x
            
            if lookup in hash_map:
                return [hash_map[lookup], i]
            
            hash_map[x] = i
            