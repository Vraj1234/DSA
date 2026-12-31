class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        heap = []
        for key, val in c.items():
            heapq.heappush(heap, (-1*val, key))
        
        res = []
        while k:
            val, key = heapq.heappop(heap)
            val = val*-1
            res.append(key)    
            k-=1
        return res


            