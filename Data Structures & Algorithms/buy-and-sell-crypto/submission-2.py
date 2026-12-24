class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        max_profit = 0
        
        while right < len(prices):

            temp_profit = prices[right] - prices[left]
            max_profit = max(temp_profit, max_profit)

            if temp_profit < 0:
                left = right
            
            right += 1
        
        return max_profit