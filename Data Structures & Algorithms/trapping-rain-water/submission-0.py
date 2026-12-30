class Solution:
    def trap(self, height: List[int]) -> int:
        # calculate how much water can be trapped between the bars
        n = len(height)
        leftMax = [0] * n
        rightMax = [0] * n
        accumlatedWater = [0] * n

        leftMax[0] = height[0]
        rightMax[n-1] = height[n-1]

        for i in range(1, n):
            leftMax[i] = max(leftMax[i-1], height[i])
        
        for j in range(n-2,-1,-1):
            rightMax[j] = max(rightMax[j+1], height[j])

        for i in range(n):
            accumlatedWater[i] = max(0, min(leftMax[i],rightMax[i]) - height[i])
        
        return sum(accumlatedWater)
