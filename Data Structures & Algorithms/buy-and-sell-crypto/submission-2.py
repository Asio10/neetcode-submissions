class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r=0,1
        maximo=0
        while r<len(prices):
            precio=prices[r]-prices[l]
            maximo=max(maximo,precio)
            if prices[l]>=prices[r]:
                l=r
            r+=1
        return maximo
