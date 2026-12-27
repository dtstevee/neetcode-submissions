class Solution:
    def numDecodings(self, s: str) -> int:
        # dp[i] denotes the total numbers of combinations for last nums[i]
        dp = [0] * (len(s) + 1)

        dp[0] = 1
        
        for i in range(1, len(s)+1):
            if s[i-1] != "0":
                dp[i] += dp[i-1]
            if s[i-2] != "0" and int(s[i-2] + s[i-1]) in range(1,27) and i >= 2:
                dp[i] += dp[i-2]

        return dp[-1]