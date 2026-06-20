print("📈 Stock Portfolio Tracker")
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 200
}
stock = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))
if stock in stocks:
    total = stocks[stock] * quantity

    print("Stock:", stock)
    print("Price:", stocks[stock])
    print("Total Investment =", total)
else:
    print("Stock not available")