class Solution:
    def countSubstrings(self, s: str) -> int:
        dp = [[0] * len(s) for _ in range(len(s))]
        
        for i in range(len(s)):
            dp[i][i] = 1
        
        for length in range(2, len(s) + 1):
            for i in range(len(s) - length + 1):
                j = i + length - 1

                if length == 2:
                    dp[i][j] = 1 if (s[i] == s[j]) else 0
                else:
                    dp[i][j] = 1 if (dp[i+1][j-1] == 1) and (s[i] == s[j]) else 0
        
        result = sum(sum(item) for item in dp)
        
        return result
        