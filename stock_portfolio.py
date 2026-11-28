# STOCK PORTFOLIO TRACKER

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 175,
    "TSLA": 250
}

portfolio = {}
total_investment = 0

print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, "- $", price)

while True:
    stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock symbol! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print("Stock added successfully!")

print("\n===================================")
print("         PORTFOLIO SUMMARY")
print("===================================")

if not portfolio:
    print("No stocks added.")

else:
    print("\nStock      Quantity      Price      Total")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity
        total_investment += investment

        print(
            stock,
            "       ",
            quantity,
            "          $",
            price,
            "      $",
            investment
        )

    print("\n-----------------------------------")
    print("Total Investment: $", total_investment)

print("\nThank you for using Stock Portfolio Tracker!")
