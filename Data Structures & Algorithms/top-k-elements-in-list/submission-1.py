class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        from collections import Counter

        result = []

        bucket_sort = [[] for _ in range(len(nums)+1)]
        
        nums_c = Counter(nums)

        for i,j in nums_c.items():
            bucket_sort[j].append(i)

        for i in range(len(bucket_sort) - 1, 0, -1):
            for j in bucket_sort[i]:
                result.append(j)
        
        return result[:k]
                

        