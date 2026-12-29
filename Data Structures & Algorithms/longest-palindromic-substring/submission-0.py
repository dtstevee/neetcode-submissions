class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = [[0]*len(s) for _ in range(len(s))]

        result = [0, 0, 1]
        
        for i in range(len(s)):
            dp[i][i] = 1
        
        for length in range(2, len(s) + 1):
            for i in range(len(s) - length + 1):
                j = i + length - 1
                
                if length == 2:
                    dp[i][j] = 1 if s[i] == s[j] else 0
                else:
                    dp[i][j] = 1 if s[i] == s[j] and dp[i+1][j-1] == 1 else 0
                
                if dp[i][j] == 1 and length > result[2]:
                    result = [i ,j , length]
        
        return s[result[0]:result[1]+1]
        