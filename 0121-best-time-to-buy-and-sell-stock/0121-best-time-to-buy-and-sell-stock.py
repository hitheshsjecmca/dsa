class Solution(object):
    def maxProfit(self, prices):

        min_price=prices[0]
        min_profit=0

        for price in prices:
            min_price=min(price,min_price)

            profit=price-min_price

            min_profit=max(profit,min_profit)

        return min_profit
        