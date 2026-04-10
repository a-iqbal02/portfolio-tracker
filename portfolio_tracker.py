#Ahmed Iqbal
#Equity Portfolio Tracker with Live Market Data 
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

# ── Portfolio Configuration ───────────────────────────────────────────────────
# Edit these to reflect your sample portfolio
# Format: "TICKER": (number_of_shares, purchase_price_per_share)
PORTFOLIO = {
    "AAPL": (10, 150.00),
    "MSFT": (5, 310.00),
    "JPM":  (8, 185.00),
    "GOOGL": (3, 140.00),
}

START_DATE = "2024-01-01"
END_DATE   = datetime.today().strftime("%Y-%m-%d")

# ── Pull Price Data ───────────────────────────────────────────────────────────
tickers = list(PORTFOLIO.keys()) + ["SPY"]
print("Fetching market data...")
raw = yf.download(tickers, start=START_DATE, end=END_DATE, auto_adjust=True)
prices = raw["Close"]

# ── Calculate Portfolio Value Over Time ───────────────────────────────────────
portfolio_value = pd.Series(0.0, index=prices.index)
for ticker, (shares, _) in PORTFOLIO.items():
    portfolio_value += prices[ticker].values

# ── Normalize to 100 for Comparison ──────────────────────────────────────────
portfolio_norm = (portfolio_value / portfolio_value.iloc[0]) * 100
spy_norm       = (prices["SPY"] / prices["SPY"].iloc[0]) * 100

# ── Current Holdings Summary ──────────────────────────────────────────────────
print("\n--- Portfolio Summary ---")
total_cost  = 0
total_value = 0
for ticker, (shares, purchase_price) in PORTFOLIO.items():
    current_price = float(prices[ticker].iloc[-1])
    cost_basis    = shares * purchase_price
    current_val   = shares * current_price
    gain_loss     = current_val - cost_basis
    pct_return    = (gain_loss / cost_basis) * 100
    total_cost   += cost_basis
    total_value  += current_val
    print(f"{ticker:6} | Shares: {shares:4} | Cost: ${cost_basis:>9,.2f} | "
          f"Value: ${current_val:>9,.2f} | Return: {pct_return:>+.2f}%")

total_return = ((total_value - total_cost) / total_cost) * 100
print(f"\nTotal Portfolio | Cost: ${total_cost:>9,.2f} | "
      f"Value: ${total_value:>9,.2f} | Return: {total_return:>+.2f}%")

# ── Sharpe Ratio ──────────────────────────────────────────────────────────────
import numpy as np

daily_returns = portfolio_value.pct_change().dropna()
risk_free_rate = 0.045  # approximate current T-bill rate
excess_returns = daily_returns - (risk_free_rate / 252)
sharpe_ratio = (excess_returns.mean() / excess_returns.std()) * np.sqrt(252)
print(f"Sharpe Ratio:   {sharpe_ratio:.2f}")

# ── Plot ──────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(portfolio_norm.index, portfolio_norm.values,
        label="My Portfolio", color="#0a2342", linewidth=2)
ax.plot(spy_norm.index, spy_norm.values,
        label="S&P 500 (SPY)", color="#b8860b", linewidth=2, linestyle="--")

ax.set_title("Portfolio Performance vs S&P 500", fontsize=16,
             fontweight="bold", pad=15)
ax.set_ylabel("Growth of $100 Invested", fontsize=12)
ax.set_xlabel("Date", fontsize=12)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("portfolio_performance.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nChart saved as portfolio_performance.png")
