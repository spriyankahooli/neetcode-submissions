class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total_sum = sum(nums)
        leftsum =0
        for i,num in enumerate(nums):
            if leftsum == total_sum-leftsum -num:
                return i
            leftsum+=num
        return -1