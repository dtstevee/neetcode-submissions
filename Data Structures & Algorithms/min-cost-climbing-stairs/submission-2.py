class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        step_1 = 0
        step_2 = 0

        if len(cost) <= 2:
            return min(cost[0],cost[1])

        for index in range(2, len(cost)+1):
            temp_step_1 = step_1 + cost[index - 2]
            temp_step_2 = step_2 + cost[index - 1]

            step_1 = step_2
            step_2 = min(temp_step_1,temp_step_2)

        return step_2
        
        