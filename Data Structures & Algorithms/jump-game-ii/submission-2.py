class Solution:
    def jump(self, nums: List[int]) -> int:
        # dp(s): min no of jumps to s
        # each s we loop back see who can reach?
        # i+nums[i] > s then means can

        farthest = 0
        curr_end = 0
        jump = 0
        for i in range(len(nums)-1):
            farthest = max(nums[i]+i, farthest)
            if i == curr_end:
                jump += 1
                curr_end = farthest
        return jump

        
