def max_profit(prices):
    if not prices:
        return 0

    min_price = prices[0]
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit

print("enter the stock prices for seven days separated by spaces:")
prices = list(map(int, input().split()))
profit = max_profit(prices)
print(f"The maximum profit you can get is: {profit}")
