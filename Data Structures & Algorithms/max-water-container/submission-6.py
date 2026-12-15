class Solution:
    def maxArea(self, heights: List[int]) -> int:
        biggestArea = 0
        l,r = 0, len(heights) - 1

        while l < r:
            # r-l is the width
            currArea = min(heights[l],heights[r]) * (r-l)
            biggestArea = max(biggestArea, currArea)

            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        
        return biggestArea
