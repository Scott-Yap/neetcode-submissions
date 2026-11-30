class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # cat , crabt 
        # dp(i,j): lcs up to ind i and j
        # at each step whether text1[i] == text2[j] or not equal 
        # if equal then = dp(i-1,j-1) + 1
        # if not then max(dp(i-1,j), dp(i,j-1))
        # base dp() either one -1 means done so return 0 
        
        dp = {}

        def solve(i,j):
            if i<0 or j<0:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            if text1[i] == text2[j]:
                dp[(i,j)] = solve(i-1,j-1) + 1
            else:
                dp[(i,j)] = max(solve(i-1,j), solve(i,j-1))
            return dp[(i,j)]
        return solve(len(text1)-1, len(text2)-1)