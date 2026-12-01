class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        freq = math.ceil(n//2)
        seen ={}
        for num in nums:
            seen[num]= seen.get(num,0)+1
            if seen[num] > freq:
                return num
        return -1
        