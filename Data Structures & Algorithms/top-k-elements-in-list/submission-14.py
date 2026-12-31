class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        counts = {}

        for num in nums:
            counts[num]=counts.get(num,0)+1
        
        bucket = [[] for _ in range(len(nums)+1)]

        for num,val in counts.items():
            bucket[val].append(num)
        res = []
        for i in range(len(bucket)-1,-1,-1):
            for num in bucket[i]:
                res.append(num)
                if len(res)==k:
                    return res
