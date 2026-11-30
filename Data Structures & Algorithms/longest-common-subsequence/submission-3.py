class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # cat , crabt 
        # dp(i,j): lcs up to ind i and j
        # at each step whether text1[i] == text2[j] or not equal 
        # if equal then = dp(i-1,j-1) + 1
        # if not then max(dp(i-1,j), dp(i,j-1))
        # base dp() either one -1 means done so return 0 
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        n, m = len(text1), len(text2)
        dp = [0] * (m + 1)

        for i in range(1, n + 1):
            prev_diag = 0

            for j in range(1, m + 1):
                temp = dp[j]

                if text1[i-1] == text2[j-1]:
                    dp[j] = prev_diag + 1
                else:
                    dp[j] = max(dp[j], dp[j-1])

                prev_diag = temp

        return dp[m]
        
