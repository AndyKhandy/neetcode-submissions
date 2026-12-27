class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # we want the zero padded prefix and suffix stuff
        # prefix[i] doesn't include i 
        # prefix[i+1] does include i 

        n = len(nums)
        res = [1] * n
        prefix = [1] * (n+1)
        postfix = [1] * (n+1)

        for i in range(n):
            # we get the previous value and 
            prefix[i+1] = prefix[i] * nums[i]

        for i in range(n-1, -1, -1):
            postfix[i] = postfix[i+1] * nums[i]

        for i in range(n):
            res[i] = prefix[i] * postfix[i+1]

        return res

         