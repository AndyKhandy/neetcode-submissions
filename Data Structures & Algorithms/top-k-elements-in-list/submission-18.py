class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # return the k most frequent elements within the array
        # may return the oputput in any order

        # k = 2 so we want the two more frequent elements in the array

        freq = Counter(nums)

        heap = []

        for num, freq in freq.items():
            # num is the number and freq is how frequent it is
            heapq.heappush(heap,(freq,num))
            # the heap determiens the ordering based on freq
            # we use min heap here because popping allows us to get rid 
            # of the smallest frequency and keep only k values maximum
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for i in range(k):
            _, num = heapq.heappop(heap)
            res.append(num)
        
        return res

            