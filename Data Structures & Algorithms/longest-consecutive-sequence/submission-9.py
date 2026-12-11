class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longestDistance = 0
        seen = set(nums)

        for n in seen:
            # if there is no previous value it's the start of a sequence!
            if n - 1 not in seen:
                length = 1
                while n + length in seen:
                    length+=1
                longestDistance = max(longestDistance, length)
        
        return longestDistance
