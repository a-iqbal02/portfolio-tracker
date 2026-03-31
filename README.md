# Equity Portfolio Tracker

A Python tool that tracks a stock portfolio against the S&P 500 using live market data.

## What it does
- Pulls real-time price data via the Yahoo Finance API
- Calculates current value, cost basis, and return for each holding
- Computes total portfolio return vs purchase price
- Benchmarks performance against the S&P 500 (SPY)
- Generates a performance chart and saves it as a PNG

## Sample Output

![Portfolio Performance](portfolio_performance.png)

## Tech Stack
- Python
- yfinance — live market data
- Pandas — data manipulation and return calculations
- Matplotlib — performance visualization

## How to Run

1. Clone the repo
2. Install dependencies:
```
   pip install yfinance pandas matplotlib
```
3. Edit the `PORTFOLIO` dictionary in `portfolio_tracker.py` with your tickers, share counts, and purchase prices
4. Run:
```
   python portfolio_tracker.py
```

## Skills Demonstrated
- Financial return attribution and portfolio analysis
- Working with live market data APIs
- Data manipulation with Pandas
- Data visualization with Matplotlib
