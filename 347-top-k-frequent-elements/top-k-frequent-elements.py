class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        heap = []
        for key, val in c.items():
            heapq.heappush(heap, (val, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        while heap:
            val, key = heapq.heappop(heap)
            res.append(key)    
        return res


            