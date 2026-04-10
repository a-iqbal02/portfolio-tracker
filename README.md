# Equity Portfolio Tracker with Live Market Data

A Python tool that tracks a personal stock portfolio against the S&P 500 using live market data, calculates holding-level returns, and measures risk-adjusted performance via Sharpe ratio.

## What it does
- Pulls live equity prices via the Yahoo Finance API
- Calculates current value, cost basis, and return for each holding
- Computes total portfolio return vs purchase price
- Measures risk-adjusted performance via Sharpe ratio
- Benchmarks portfolio performance against the S&P 500 (SPY)
- Generates a performance chart and saves it as a PNG

## Sample Output

![Portfolio Performance](portfolio_performance.png)

## Tech Stack
- Python
- yfinance — live market data
- Pandas — data manipulation and return calculations
- Matplotlib — performance visualization
- NumPy — Sharpe ratio calculation

## How to Run

1. Clone the repo
2. Install dependencies:
```
pip install yfinance pandas matplotlib numpy
```
3. Edit the `PORTFOLIO` dictionary in `portfolio_tracker.py` with your own tickers, share counts, and purchase prices:
```python
PORTFOLIO = {
    "AAPL": (10, 150.00),  # (shares, purchase price per share)
    "MSFT": (5, 310.00),
    "JPM":  (8, 185.00),
    "GOOGL": (3, 140.00),
}
```
4. Set your desired date range:
```python
START_DATE = "2024-01-01"
END_DATE   = datetime.today().strftime("%Y-%m-%d")
```
5. Run:
```
py portfolio_tracker.py
```

## Sample Console Output
```
Fetching market data...

--- Portfolio Summary ---
AAPL   | Shares:   10 | Cost: $ 1,500.00 | Value: $ 1,850.00 | Return: +23.33%
MSFT   | Shares:    5 | Cost: $ 1,550.00 | Value: $ 1,920.00 | Return: +23.87%
JPM    | Shares:    8 | Cost: $ 1,480.00 | Value: $ 1,760.00 | Return: +18.92%
GOOGL  | Shares:    3 | Cost: $   420.00 | Value: $   510.00 | Return: +21.43%

Total Portfolio | Cost: $ 4,950.00 | Value: $ 6,040.00 | Return: +22.02%
Sharpe Ratio:   1.43
```

## Skills Demonstrated
- Financial return attribution and portfolio analysis
- Risk-adjusted performance measurement via Sharpe ratio
- Working with live market data APIs
- Data manipulation with Pandas
- Data visualization with Matplotlib