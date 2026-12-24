class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit =0
        minPrice = prices[0]
        for price in prices:
            if minPrice > price:
                minPrice = price 
            maxProfit = max(maxProfit,price-minPrice)
        return maxProfit 