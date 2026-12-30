class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l = 0 
        r = 1

        maxP = 0 

        while r < len(prices):
            if prices[l] < prices[r]:
                maxP = max(maxP , prices[r] - prices[l])
            else:
                # if its not low, shift it all the way to the right
                l = r 
            r += 1
        
        return maxP
        