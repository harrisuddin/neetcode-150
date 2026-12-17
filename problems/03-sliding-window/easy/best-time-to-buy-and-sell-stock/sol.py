class Solution:
    def maxProfit(self, prices: list):

        min_price = float("inf")
        max_profit = -float("inf")

        for price in prices:
            min_price = min(price, min_price)
            curr_profit = price - min_price
            max_profit = max(max_profit, curr_profit)

        return max_profit
