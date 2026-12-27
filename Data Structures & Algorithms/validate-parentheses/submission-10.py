class Solution:
    def isValid(self, s: str) -> bool:
        # we have different brackets
        # s is valid if every open bracket is closed by the same close bracket
        # open brackets closed in correct order
        # every close bracket has a corresponding open bracket of the smae type

        closingToOpen = {'}':'{', ']':'[', ')': '('}
        stack = []

        for c in s:
            if c in closingToOpen: # this means it's a closing bracket
                # if the corresponding open bracket is at the top of the stack, we can pop
                if stack and closingToOpen[c] == stack[-1]:
                    stack.pop()
                # we have a closing bracket only or wrong corresponding
                else:
                    return False
            # add the opening bracket
            else:
                stack.append(c)
        return len(stack) == 0 

        