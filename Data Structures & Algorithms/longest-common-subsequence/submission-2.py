class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # cat , crabt 
        # dp(i,j): lcs up to ind i and j
        # at each step whether text1[i] == text2[j] or not equal 
        # if equal then = dp(i-1,j-1) + 1
        # if not then max(dp(i-1,j), dp(i,j-1))
        # base dp() either one -1 means done so return 0 
        
        dp = [[0] * (len(text2)+1) for _ in range(len(text1)+1)]
        
        for i in range(1, len(text1)+1):
            for j in range(1, len(text2)+1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])

        return dp[len(text1)][len(text2)]

        
