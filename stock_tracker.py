import csv
from datetime import datetime

# A dictionary of hardcoded stock prices (price per share in USD)
STOCK_PRICES = {
    "AAPL":  180.00,   # Apple
    "TSLA":  250.00,   # Tesla
    "GOOGL": 140.00,   # Alphabet
    "AMZN":  178.00,   # Amazon
    "MSFT":  415.00,   # Microsoft
    "META":  505.00,   # Meta
    "NFLX":  635.00,   # Netflix
    "NVDA":  875.00,   # NVIDIA
}

# FUNCTION 1 — Show all available stocks and their prices

def show_available_stocks():
    print("\n  Available Stocks")
    print("  " + "-" * 28)
    print(f"  {'Symbol':<8}  {'Price (USD)':>10}")
    print("  " + "-" * 28)

    for symbol, price in STOCK_PRICES.items():   # loop through dictionary items
        print(f"  {symbol:<8}  ${price:>9.2f}")

    print("  " + "-" * 28)


# FUNCTION 2 — Ask for a valid stock symbol

def get_symbol():
    while True:
        symbol = input("\n  Enter stock symbol (or 'done' to finish) : ").strip().upper()

        if symbol == "DONE":
            return "DONE"
        elif symbol in STOCK_PRICES:   # check if the key exists in the dictionary
            return symbol
        else:
            print(f"  Sorry, '{symbol}' is not available. Pick from the list above.")


# FUNCTION 3 — Ask for a valid quantity

def get_quantity(symbol):
    while True:
        try:
            qty = int(input(f"  How many shares of {symbol}? : ").strip())
            if qty <= 0:
                print("  Please enter a number greater than 0.")
            else:
                return qty
        except ValueError:
            print("  That's not a valid number. Try again.")


# FUNCTION 4 — Show the full portfolio and return the grand total

def show_portfolio(portfolio):
    print("\n  Your Portfolio")
    print("  " + "-" * 44)
    print(f"  {'Symbol':<8}  {'Qty':>5}  {'Price':>10}  {'Total':>12}")
    print("  " + "-" * 44)

    grand_total = 0   # running total of the whole portfolio

    for symbol, qty in portfolio.items():   # loop through the user's portfolio dictionary
        price = STOCK_PRICES[symbol]        # look up the price for this stock
        total = price * qty                 # simple arithmetic: price × quantity
        grand_total += total                # add to the running total

        print(f"  {symbol:<8}  {qty:>5}  ${price:>9.2f}  ${total:>11.2f}")

    print("  " + "-" * 44)
    print(f"  {'TOTAL INVESTMENT VALUE':<26}  ${grand_total:>11.2f}")
    print("  " + "-" * 44)

    return grand_total


# FUNCTION 5 — Save the portfolio report to a CSV file

def save_to_csv(portfolio, grand_total):
    filename  = "portfolio_report.csv"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, mode="w", newline="") as file:   # open file for writing
        writer = csv.writer(file)

        writer.writerow(["Stock Portfolio Report"])
        writer.writerow(["Generated On", timestamp])
        writer.writerow([])
        writer.writerow(["Symbol", "Quantity", "Price per Share (USD)", "Total Value (USD)"])

        for symbol, qty in portfolio.items():
            price = STOCK_PRICES[symbol]
            total = price * qty
            writer.writerow([symbol, qty, f"{price:.2f}", f"{total:.2f}"])

        writer.writerow([])
        writer.writerow(["", "", "TOTAL INVESTMENT", f"{grand_total:.2f}"])

    print(f"\n  Report saved as '{filename}'")


# MAIN — collect stocks, show summary, optionally save to CSV
print("=" * 44)
print("      STOCK PORTFOLIO TRACKER")
print("      Investment Value Calculator")
print("=" * 44)

show_available_stocks()

portfolio = {}   # dictionary to store the user's stocks: { symbol: quantity }

print("\n  Enter your stocks one by one. Type 'done' when finished.\n")

while True:
    symbol = get_symbol()

    if symbol == "DONE":
        if not portfolio:                      # check if dictionary is still empty
            print("  You haven't added any stocks yet. Add at least one.")
            continue
        break

    qty = get_quantity(symbol)

    if symbol in portfolio:                    # stock already added — update quantity
        portfolio[symbol] += qty
        print(f"  Updated {symbol} — now {portfolio[symbol]} share(s) total.")
    else:                                        # new stock — add it to the dictionary
        portfolio[symbol] = qty
        print(f"  Added {qty} share(s) of {symbol}.")

print("\n" + "=" * 44)
grand_total = show_portfolio(portfolio)

print()
save = input("  Save report to CSV file? (yes / no) : ").strip().lower()

if save in ("yes", "y"):
    save_to_csv(portfolio, grand_total)
else:
    print("  Report not saved.")

print("\n  Thank you for using Stock Portfolio Tracker!")
print("=" * 44)
