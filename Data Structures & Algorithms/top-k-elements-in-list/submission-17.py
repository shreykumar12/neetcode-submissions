class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)
        buckets = []
        res = []
        for i in range(len(nums) + 1):
            buckets.append([])
        for val, freq in freqs.items():
            buckets[freq].append(val)
        for bucket in reversed(buckets):
            if bucket:
                for elm in bucket:
                    if len(res) < k:
                        res.append(elm)
                    if len(res) == k:
                        return res
        return res