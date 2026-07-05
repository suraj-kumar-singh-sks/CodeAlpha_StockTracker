# 📈 Stock Portfolio Tracker

A console-based stock tracker that calculates the total value of a user's investments using hardcoded stock prices, with an option to save the report as a CSV file.

---

## 📌 Project Info

| Detail | Info |
|---|---|
| Task | Task 2 — Stock Portfolio Tracker |
| Language | Python 3 |
| Libraries Used | `csv`, `datetime` (both built-in) |
| Type | Console / Terminal Application |

---

## 🧠 Python Concepts Used

| Concept | Where it's applied |
|---|---|
| `dictionary` | `STOCK_PRICES` stores stock symbols and prices; `portfolio` stores what the user owns |
| `input / output` | `input()` collects stock symbols and quantities; `print()` displays the report |
| `arithmetic` | `price * qty` calculates each stock's value; running total adds them up |
| `file handling` | `csv.writer()` saves the final report to a `.csv` file |
| `loops` | `while` loop collects stocks; `for` loops iterate over dictionary items |
| `if-else` | Validates input and checks if a stock is already in the portfolio |
| `functions` | 5 functions — each handles one specific job |

---

## 🎮 How It Works

1. The program shows a list of available stocks and their prices
2. You enter a stock symbol (e.g. `AAPL`) and how many shares you own
3. Repeat for as many stocks as you like — type `done` when finished
4. The program displays a full table with price, quantity, and total per stock
5. It shows your **total investment value**
6. You can choose to save the report as a `.csv` file

---

## 🖥️ Demo

```
============================================
      STOCK PORTFOLIO TRACKER
      Investment Value Calculator
============================================

  Available Stocks
  ----------------------------
  Symbol      Price (USD)
  ----------------------------
  AAPL          $180.00
  TSLA          $250.00
  GOOGL         $140.00
  AMZN          $178.00
  MSFT          $415.00
  META          $505.00
  NFLX          $635.00
  NVDA          $875.00
  ----------------------------

  Enter your stocks one by one. Type 'done' when finished.

  Enter stock symbol (or 'done' to finish) : AAPL
  How many shares of AAPL? : 10
  Added 10 share(s) of AAPL.

  Enter stock symbol (or 'done' to finish) : TSLA
  How many shares of TSLA? : 5
  Added 5 share(s) of TSLA.

  Enter stock symbol (or 'done' to finish) : done

============================================

  Your Portfolio
  --------------------------------------------
  Symbol        Qty       Price         Total
  --------------------------------------------
  AAPL           10     $180.00     $1800.00
  TSLA            5     $250.00     $1250.00
  --------------------------------------------
  TOTAL INVESTMENT VALUE       $3050.00
  --------------------------------------------

  Save report to CSV file? (yes / no) : yes

  Report saved as 'portfolio_report.csv'

  Thank you for using Stock Portfolio Tracker!
============================================
```

---

## ⚙️ Program Flow

```
Program starts
      │
      ▼
show_available_stocks()
  → loops through STOCK_PRICES dictionary
  → prints each symbol and price
      │
      ▼
Input loop (while True)
  │
  ├── get_symbol()
  │     → checks if symbol exists in STOCK_PRICES dictionary
  │
  ├── get_quantity()
  │     → validates a positive whole number
  │
  └── portfolio[symbol] = qty   (or added to existing quantity)
      │
      ▼
show_portfolio()
  → loops through portfolio dictionary
  → price × quantity = total per stock
  → adds up grand_total
      │
      ▼
save_to_csv()  (optional)
  → writes all rows + total to portfolio_report.csv
```

---

## 📁 Project Structure

```
CodeAlpha_StockPortfolioTracker/
│
├── stock_tracker.py       # Main program — all logic in one file
├── README.md              # Project documentation
├── requirements.txt       # Dependency info (none needed — built-in only)
├── sample_output.csv      # Example of the generated report format
└── .gitignore             # Excludes generated reports and cache files
```

---

## 🔧 Functions Overview

| Function | What it does |
|---|---|
| `show_available_stocks()` | Displays all stocks and prices from the dictionary |
| `get_symbol()` | Validates and returns a stock symbol that exists in `STOCK_PRICES` |
| `get_quantity(symbol)` | Validates and returns a positive whole number |
| `show_portfolio(portfolio)` | Displays the full table and returns the grand total |
| `save_to_csv(portfolio, grand_total)` | Writes the report to a `.csv` file with a timestamp |

---

## 📊 Dictionaries Used in This Project

| Dictionary | Purpose |
|---|---|
| `STOCK_PRICES` | Hardcoded — maps each stock symbol to its price per share |
| `portfolio` | Built from user input — maps each owned stock symbol to quantity |

---

## 🛡️ Edge Cases Handled

- **Invalid stock symbol** — rejected with a message listing valid options
- **Negative or zero quantity** — rejected, asks again
- **Non-numeric quantity** — caught with `try/except`, asks again
- **Duplicate stock entry** — adds to the existing quantity instead of overwriting
- **Finishing with an empty portfolio** — blocked until at least one stock is added

---

## ▶️ How to Run

```bash
# Make sure Python 3 is installed
python --version

# Run the program
python stock_tracker.py
```

No installation needed — this project only uses Python's built-in `csv` and `datetime` modules. See `requirements.txt` for details.

After running with the "save" option, check the project folder for `portfolio_report.csv` — a sample is included as `sample_output.csv` for reference.

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/your-username) · [LinkedIn](https://linkedin.com/in/your-profile)
