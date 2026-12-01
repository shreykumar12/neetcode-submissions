class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        heap = []
        res = []
        for val, freq in freq.items():
            heap.append((freq, val))
        heapq.heapify_max(heap)

        while k > 0:
            res.append(heapq.heappop_max(heap)[1])
            k -= 1
        
        return res


