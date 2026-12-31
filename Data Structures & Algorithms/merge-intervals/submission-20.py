class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        merged = []
        intervals.sort(key =lambda x:x[0])
        for interval in intervals:
            if merged and merged[-1][1] >= interval[0]:
                merged[-1][1] =max(merged[-1][1], interval[1])
            else:
                merged.append(interval)
        return merged 