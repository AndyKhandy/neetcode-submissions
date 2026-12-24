class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longestLength = 0

        for num in seen:
            # we have a starting point since the num before it doesn't exist
            if num - 1 not in seen:
                length = 1
                # while the next number is in the set we want to increase hte length
                while num + length in seen:
                    length+=1
                longestLength = max(longestLength,length)
        return longestLength
