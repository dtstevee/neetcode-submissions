class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # dp[i] is the minimum cost to reach a step
        
        # base
        min_cost = [0,0]
        index = 2

        if len(cost) <= 2:
            return min(cost[0],cost[1])

        while index <= len(cost):
            step_1 = min_cost[index - 2] + cost[index - 2]
            step_2 = min_cost[index - 1] + cost[index - 1]
            min_cost.append(min(step_1, step_2))
            index += 1
        
        return min_cost[-1]
        
        