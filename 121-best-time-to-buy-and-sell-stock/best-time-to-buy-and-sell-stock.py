class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minp=float('inf')
        maxp=0

        for p in prices:
            minp= min(minp,p)
            profit =p-minp
            maxp= max(maxp,profit)
        
        return maxp