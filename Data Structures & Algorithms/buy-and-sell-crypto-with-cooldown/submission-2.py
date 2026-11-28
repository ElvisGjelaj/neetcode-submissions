class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        NOT_HOLDING, HOLDING = False, True
        n = len(prices)
        memo = {}

        def bestProfit(i, holding):
            if i >= n:
                return 0

            if (i, holding) in memo:
                return memo[(i, holding)]

            if holding:
                sell = prices[i] + bestProfit(i + 2, NOT_HOLDING)
                hold = bestProfit(i + 1, HOLDING)

                bp = max(sell, hold)

            else:
                buy = -prices[i] + bestProfit(i + 1, HOLDING)
                wait = bestProfit(i + 1, NOT_HOLDING)

                bp = max(buy, wait)

            memo[(i, holding)] = bp
            return bp

        return bestProfit(0, NOT_HOLDING)
            
        