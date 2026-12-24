class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # maintain a max heap and pop the

        import heapq

        new_nums = [-x for x in nums]
        heapq.heapify(new_nums)

        for i in range(k-1):
            heapq.heappop(new_nums)
        
        return -new_nums[0]
        