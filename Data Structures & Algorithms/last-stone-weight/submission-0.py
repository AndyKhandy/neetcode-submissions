class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # weight of the stones
        # choose the heaviest two stones and smash them together
        # assume x <= y
        # if x == y then both stones are destroyed
        # if x != y then x is destroyed and y has new weight y - x 

        # at most one stone left so 0 or 1
        # return weight of the last stone
        # if no stones return 0

        heap = [-stone for stone in stones] # produce a list with negative values for a max heap
        heapq.heapify(heap)

        # while there are enough stones to play the game
        while len(heap) > 1:
            firstStone, secondStone = -heapq.heappop(heap), -heapq.heappop(heap)
            if firstStone != secondStone:
                # this means firstStone > secondStone
                newWeight = firstStone - secondStone
                heapq.heappush(heap,-newWeight)
        
        return -heap[0] if heap else 0
