class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def check(k):
            hours =0 
            for banans in piles:
                hours+= (banans+k-1)//k
            return hours<=h
        
        left =1 
        right = max(piles)
        while left <= right:
            mid  = (left+right)//2
            if check(mid):
                right = mid-1
            else:
                left = mid+1
        return left