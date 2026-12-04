
import csv

stock_prices = {}

with open("stock_prices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stock_prices[row["Ticker"]] = float(row["Current_Price"])

portfolio = {}

print("STOCK PORTFOLIO PERFORMANCE TRACKER")
print("-" * 40)

print("Available Stocks:", ", ".join(stock_prices.keys()))

while True:
    ticker = input("\nEnter stock ticker (or DONE to finish): ").upper()

    if ticker == "DONE":
        break

    if ticker not in stock_prices:
        print("Stock not available!")
        continue

    buy_price = float(input("Enter buy price: "))
    quantity = int(input("Enter share quantity: "))

    portfolio[ticker] = {
        "buy_price": buy_price,
        "quantity": quantity
    }

print("\nPORTFOLIO PERFORMANCE")
print("-" * 40)

total_investment = 0

for ticker, details in portfolio.items():
    current_price = stock_prices[ticker]
    buy_price = details["buy_price"]
    quantity = details["quantity"]

    invested = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - invested
    percentage = (profit_loss / invested) * 100

    total_investment += invested

    print(f"\nStock: {ticker}")
    print(f"Invested Amount: ${invested:.2f}")
    print(f"Current Value: ${current_value:.2f}")
    print(f"Profit/Loss: ${profit_loss:.2f}")
    print(f"Profit/Loss Percentage: {percentage:.2f}%")

print("\nTotal Investment: $", round(total_investment, 2))

with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Ticker", "Buy Price", "Quantity", "Current Price",
        "Invested Amount", "Current Value", "Profit/Loss",
        "Profit/Loss Percentage"
    ])

    for ticker, details in portfolio.items():
        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = stock_prices[ticker]

        invested = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100

        writer.writerow([
            ticker, buy_price, quantity, current_price,
            invested, current_value, profit_loss, percentage
        ])

print("\nPortfolio saved to portfolio_summary.csv")
