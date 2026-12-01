from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)
        curmin = 1000000
        profit = 0
        for i in range(n):
            curprofit = prices[i]-curmin
            profit = max(profit, curprofit)
            curmin= min(curmin, prices[i])
        return profit

print(Solution().maxProfit([10,1,5,6,7,1]))