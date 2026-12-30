class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        t1_len, t2_len = len(text1) + 1, len(text2) + 1

        dp = [[0] * (t2_len) for _ in range(t1_len)]
        
        for i in range(1, t1_len):
            for j in range(1, t2_len):
                if text1[i - 1] != text2[j-1]:
                    dp[i][j] = max(dp[i-1][j],dp[i][j-1])
                else:
                    dp[i][j] = dp[i-1][j-1] + 1
        
        return dp[-1][-1]