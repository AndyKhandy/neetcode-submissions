class Solution:
    def climbStairs(self, n: int) -> int:
                # it takes n steps to reach the top
        # climb 1 or 2 steps, how many ways can you climb to the top


        dp = [1] * 2

        for i in range(2,n+1):
            next = dp[0] + dp[1]
            dp.pop(0)
            dp.append(next)
        
        return dp[1]