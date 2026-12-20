class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {0:1, 1:1}

        def recurrance(step):
            if step in memo:
                return memo[step]
        
            prev1 = recurrance(step-1)
            prev2 = recurrance(step-2)

            value = prev1 + prev2
            memo[step] = value
            return value

        return recurrance(n)
        