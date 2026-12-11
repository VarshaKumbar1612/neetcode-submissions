class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []

        freq = {}

        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        buckets = [[] for _ in range(len(nums)+1)]
        for value, count in freq.items():
            buckets[count].append(value)
        
        for i in range(len(buckets)-1, 0, -1):
            for value in buckets[i]:
                res.append(value)
                if len(res) == k:
                    return res
        
        return res
