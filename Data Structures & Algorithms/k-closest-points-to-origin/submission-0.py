class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # we are given a 2D array or an array with points in it
        # we wan to get the k closest points to the origin (0,0)
        # we are also given the formula yayyy

        # we will use a heap approach where we want the top k lowest distances
        # so I will have to use a max heap here I believe

        heap = [] # will represent (distance, [] the point)

        for point in points:
            x1,y1 = point
            dist = math.sqrt(x1**2 + y1**2)
            heapq.heappush(heap,(-dist, point))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [point for dist,point in heap]
        