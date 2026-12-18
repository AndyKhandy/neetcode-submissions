class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # we have a temperatuers array and we want to return a result
        # array where result[i] is the number of days after the ith day
        # before a warmer temperatures appears on a future day
        # result[i] = 0 if there is no warmer day

        result = [0] * len(temperatures)
        stack = [] # the items will contain (value, index)

        for i,temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                _,index = stack.pop()
                result[index] = i - index
            stack.append((temp,i))

        return result