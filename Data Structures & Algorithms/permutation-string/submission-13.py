class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        # return true if s2 contains a permutation of s1
        # input is all lowercase
        s1Freq,s2Freq = Counter(s1), Counter(s2[:len(s1)])

        if s1Freq == s2Freq:
            return True
        
        l = 0
        for r in range(len(s1), len(s2)):
            # we want to start at the newest value now
            s2Freq[s2[l]]-=1
            # if the value is now 0 we want to remove the key
            if s2Freq[s2[l]] == 0:
                del s2Freq[s2[l]]
            l+=1
            s2Freq[s2[r]] = s2Freq.get(s2[r],0) + 1
            r+=1
            if s1Freq == s2Freq:
                return True
        
        return False
            
