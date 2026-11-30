class Solution:
    def jump(self, nums: List[int]) -> int:
        # dp(s): min no of jumps to s
        # each s we loop back see who can reach?
        # i+nums[i] > s then means can

        dp ={}
        def solve(s):
            if s==0:
                return 0
            if s in dp:
                return dp[s]
            num = float('inf')
            for i in range(s):
                if i+nums[i]>=s:
                    num = min(num, solve(i)+1)
            dp[s] = num
            return num
        return solve(len(nums)-1)
                    