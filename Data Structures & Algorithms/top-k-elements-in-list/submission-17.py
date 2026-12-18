class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want the k most frequent elmeents within the array
        # frequency means we need a hashmap and most frequent means a heap

        freq = {}

        for num in nums:
            freq[num] = freq.get(num,0) + 1
        
        heap = []
        for num,count in freq.items():
            # num is the number and count is hte frequency
            heapq.heappush(heap, (count,num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res