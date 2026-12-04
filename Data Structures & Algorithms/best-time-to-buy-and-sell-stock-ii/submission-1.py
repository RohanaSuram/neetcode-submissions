class Solution:
    def maxProfit(self, prices: List[int]) -> int: 
        maxProfit = 0
        l , r = 0,1
        totalProfit = 0
        while r < len(prices):
            if prices[l] < prices[r]:
                totalProfit += (prices[r] - prices[l])
            l = r
            r += 1
        return totalProfit

            
        