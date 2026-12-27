class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, sell = 0,0
        maxP = float("-inf")

        while sell<len(prices):
            cPro = prices[sell] - prices[buy]
            if cPro < 0:
                buy = sell
            else:
                maxP = max(maxP, cPro)
            sell+=1
        # if maxP == 0:

        return maxP