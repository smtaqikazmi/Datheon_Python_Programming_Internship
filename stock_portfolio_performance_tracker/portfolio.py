
import yfinance as yf
import csv
from datetime import datetime

# Step 1: Create portfolio dictionary
portfolio = {}

print("===================================")
print("   STOCK PORTFOLIO TRACKER")
print("===================================")

# Step 2: Get stock information from user
while True:

    ticker = input("\nEnter Stock Symbol (e.g. AAPL): ").upper().strip()

    if not ticker:
        print("Please enter a valid stock symbol.")
        continue

    try:
        buy_price = float(input("Enter Buying Price: "))
        shares = int(input("Enter Number of Shares: "))

        if buy_price <= 0 or shares <= 0:
            print("Price and shares must be greater than zero.")
            continue

    except ValueError:
        print("Invalid input! Please enter numbers.")
        continue

    # Step 3: Store data in dictionary
    if ticker in portfolio:
        portfolio[ticker]["total_cost"] += buy_price * shares
        portfolio[ticker]["shares"] += shares
    else:
        portfolio[ticker] = {
            "shares": shares,
            "total_cost": buy_price * shares
        }

    print("Stock added successfully!")

    choice = input("Add another stock? (yes/no): ").lower()

    if choice != "yes":
        break


# Step 4: Get latest available stock prices
print("\nFetching stock prices...\n")

results = []

total_invested = 0
total_market_value = 0

for ticker, details in portfolio.items():

    try:
        stock = yf.Ticker(ticker)

        history = stock.history(period="5d")

        if history.empty:
            print("Price not available for", ticker)
            continue

        current_price = float(history["Close"].dropna().iloc[-1])

        shares = details["shares"]

        invested = details["total_cost"]

        average_buy_price = invested / shares

        market_value = current_price * shares

        profit_loss = market_value - invested

        percentage = (profit_loss / invested) * 100

        total_invested += invested
        total_market_value += market_value

        # Step 5: Store calculated results
        results.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ticker,
            shares,
            round(average_buy_price, 2),
            round(current_price, 2),
            round(invested, 2),
            round(market_value, 2),
            round(profit_loss, 2),
            round(percentage, 2)
        ])

        print("-----------------------------------")
        print("Stock:", ticker)
        print("Shares:", shares)
        print("Buying Price (Average):", round(average_buy_price, 2))
        print("Current Price:", round(current_price, 2))
        print("Invested Amount:", round(invested, 2))
        print("Market Value:", round(market_value, 2))
        print("Profit/Loss:", round(profit_loss, 2))
        print("Gain/Loss Percentage:", round(percentage, 2), "%")

    except Exception as error:
        print("Error fetching", ticker, ":", error)


# Step 6: Calculate total portfolio performance
if results:

    total_profit_loss = total_market_value - total_invested

    total_percentage = (
        total_profit_loss / total_invested
    ) * 100

    print("\n===================================")
    print("       PORTFOLIO SUMMARY")
    print("===================================")

    print("Total Invested:", round(total_invested, 2))
    print("Current Portfolio Value:", round(total_market_value, 2))
    print("Total Profit/Loss:", round(total_profit_loss, 2))
    print("Overall Gain/Loss:", round(total_percentage, 2), "%")

    # Step 7: Save results into CSV file
    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Date",
            "Ticker",
            "Shares",
            "Average Buy Price",
            "Current Price",
            "Invested Amount",
            "Market Value",
            "Profit/Loss",
            "Gain/Loss Percentage"
        ])

        writer.writerows(results)

        writer.writerow([
            "TOTAL",
            "",
            "",
            "",
            "",
            round(total_invested, 2),
            round(total_market_value, 2),
            round(total_profit_loss, 2),
            round(total_percentage, 2)
        ])

    print("\nPortfolio saved successfully!")
    print("File generated:", filename)

else:
    print("\nNo stock prices could be retrieved.")
    print("CSV file was not generated.")
