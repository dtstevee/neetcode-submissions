class Solution:
    def dfs(self, coins, amount, hash_map):
        best = float("inf")

        if amount == 0:
            return 0

        elif amount < 0:
            return float("inf")

        if amount in hash_map:
            return hash_map[amount]
        
        for coin in coins:
            result = self.dfs(coins, amount - coin, hash_map)
            best = min(best, result + 1)
        
        hash_map[amount] = best
        
        return best 
    def coinChange(self, coins: List[int], amount: int) -> int:
        result = self.dfs(coins,amount,dict())
        
        return result if result < float("inf") else -1