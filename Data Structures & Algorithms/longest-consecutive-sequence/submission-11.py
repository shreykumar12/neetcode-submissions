class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0

        for num in nums:
            seq = 1
            if num - 1 not in nums:
                val = num + 1
                while val in nums:
                    seq += 1
                    val += 1
                res = max(res, seq)
            
        return res