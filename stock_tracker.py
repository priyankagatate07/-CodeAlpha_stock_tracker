prices = {"AAPL": 180, "TSLA": 250}

stock = input("Enter stock name: ").upper()

quantity = int(input("Enter quantity: "))

if stock in prices:
    total = prices[stock] * quantity
    print(f"Total investment: {total}")
    with open("portfolio.txt", "w") as f:
        f.write(f"Stock: {stock}, Quantity: {quantity}, Total: {total}")
else:
    print("Stock not found")