class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq
        
        stones_n = [-x for x in stones]
        heapq.heapify(stones_n)

        while len(stones_n) > 1:
            stone_1 = -heapq.heappop(stones_n)
            stone_2 = -heapq.heappop(stones_n)
            diff = abs(stone_1 - stone_2)
            
            if diff != 0:
                heapq.heappush(stones_n, -diff)
        return -heapq.heappop(stones_n) if len(stones_n) != 0 else 0