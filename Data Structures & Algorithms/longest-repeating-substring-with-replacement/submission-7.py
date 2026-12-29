class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # choose up to k characters of the string and replace them with any other uppercase English character
        # return the length of the longest substring that contians only one distinct character
        l = 0
        freq = {}
        maxLength = 0

        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r],0) + 1
            # here we would get 
            # {
            # X:1
            # Y:2
            #}

            # in XYY Y is the maximum amount so we can replace one more X
            # this while loop would run for example if we had XXXXYYY
            while (r-l+1) - max(freq.values()) > k:
                freq[s[l]]-=1
                l+=1
            
            maxLength = max(maxLength, (r-l+1))
        return maxLength
