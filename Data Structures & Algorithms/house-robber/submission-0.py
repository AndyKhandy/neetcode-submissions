class Solution:
    def rob(self, nums: List[int]) -> int:
                # can't rob two adjacent houses 
        # return max amount of money you can rob without alerting the police

        # dp[i] represents the maximum obtainable money from houses 0 through i, regardless of whether house i is robbed.

        # dp[0] = nums[0]
        # dp[1] = max(nums[0], nums[1])
        n = len(nums)
        dp = [0] * n

        if n == 1:
            return nums[0]

        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])

        for i in range(2,n):
            dp[i] = max(nums[i] + dp[i-2], dp[i-1])
        
        return dp[n-1]