class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            
            res += str(len(s)) + "#" + s
        return res
        # we would get "5#Hello5#World"

    def decode(self, s: str) -> List[str]:
        # our string is "5#Hello5#World"
        res = []
        l = 0
        while l < len(s):
            j = l
            while s[j] != "#":
                j+=1
            amount = int(s[l:j])
            # j is at # now 
            newString = s[j+1: j+1 + amount]
            res.append(newString)
            l = j+1+ amount
        # this is a form of group by group traversal
        return res 

