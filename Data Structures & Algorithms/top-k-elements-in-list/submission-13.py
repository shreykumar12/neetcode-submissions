class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        heap = []
        res = []

        for key in freq:
            heapq.heappush_max(heap, (freq[key], key))
        
        while k > 0:
            res.append(heapq.heappop_max(heap)[1])
            k -= 1
        
        return res

