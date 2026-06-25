import csv
# Hardcoded stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 420
}
def stock_tracker():
    print(" Stock Portfolio Tracker")
    print(f"Available stocks: {', '.join(STOCK_PRICES.keys())}\n") 
    portfolio = {}
    while True:
        stock = input("Enter stock name (or 'done' to finish): ").upper()
        if stock == "DONE":
            break
        if stock not in STOCK_PRICES:
            print(" Stock not found. Try again.")
            continue 
        qty = int(input(f"Enter quantity for {stock}: "))
        portfolio[stock] = qty 
    print("\n Portfolio Summary:")
    print(f"{'Stock':<10} {'Qty':<10} {'Price':<10} {'Value':<10}")
    print("-" * 40) 
    total = 0
    for stock, qty in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * qty
        total += value
        print(f"{stock:<10} {qty:<10} ${price:<9} ${value:<10}")
    print(f"\nTotal Investment Value: ${total}")
    # Optional: Save to CSV
    save = input("\nSave to file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, STOCK_PRICES[stock], STOCK_PRICES[stock]*qty])
            writer.writerow(["TOTAL", "", "", total])
        print(" Saved to portfolio.csv")
stock_tracker()
