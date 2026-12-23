class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        import heapq

        result = []
        euc_dis = []

        for i in points:
            temp = (-(i[0]**2 + i[1]**2), i[0], i[1])
            euc_dis.append(temp)
        
        heapq.heapify(euc_dis)
        
        while len(euc_dis) > k:
            heapq.heappop(euc_dis)
        
        for i in euc_dis:
            result.append([i[1],i[2]])

        
        return result
        