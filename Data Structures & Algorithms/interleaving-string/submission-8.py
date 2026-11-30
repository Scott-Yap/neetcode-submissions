class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # aa bbbb aa 
        # two pointers, s1, s2 -> s3 = s1+s2
        # aabb s1 aa s2bb
        # three different cases
        # if s1 match, if s2 match, if both matches
        # base cases 
        if len(s1) + len(s2) != len(s3):
            return False
        dp = [[False]*(len(s2)+1) for _ in range(len(s1)+1)]

        dp[0][0] = True
        for i in range(1,len(s1)+1):
            dp[i][0] = dp[i-1][0] and s1[i-1] == s3[i-1]
        for j in range(1,len(s2)+1):
            dp[0][j] = dp[0][j-1] and s2[j-1] == s3[j-1]


        for i in range(1,len(s1)+1):
            for j in range(1,len(s2)+1):
                if s1[i-1] == s3[i+j-1] and s2[j-1] == s3[i+j-1]:
                    dp[i][j] = dp[i-1][j] or dp[i][j-1]
                elif s1[i-1] == s3[i+j-1]:
                    dp[i][j] = dp[i-1][j]

                elif s2[j-1] == s3[i+j-1]:
                    dp[i][j] = dp[i][j-1]
        return dp[len(s1)][len(s2)]
