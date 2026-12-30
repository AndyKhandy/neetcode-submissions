class Solution:
    def trap(self, height: List[int]) -> int:
        # calculate how much water can be trapped between the bars
        n = len(height)
        l,r = 0, n-1
        leftMax,rightMax = height[l], height[r]
        water = 0

        while l < r:
            if leftMax <= rightMax:
                l+=1
                leftMax = max(leftMax, height[l])
                water+=(leftMax - height[l])
            elif leftMax > rightMax:
                # here we hvae rightMax < leftMax
                r-=1
                rightMax = max(rightMax, height[r])
                water+=(rightMax - height[r])
        
        return water

