class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        s = sum(nums)
        if s%2 != 0:
            return False

        dp = [[-1]*((s//2)+1) for _ in range(len(nums))]
        def f(i, currSum):

            if currSum == (s//2):
                return True
            
            if i == len(nums) or currSum > (s//2):
                return False

            if dp[i][currSum] != -1:
                return dp[i][currSum]

            pick = f(i+1, currSum+nums[i])
            if pick:
                dp[i][currSum] = True
                return dp[i][currSum]
            
            not_pick = f(i+1, currSum)
            if not_pick:
                dp[i][currSum] = True
                return dp[i][currSum]
            
            dp[i][currSum] = False
            return dp[i][currSum]
        
        return f(0, 0)

        
        