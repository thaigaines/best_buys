# Best Buys

A small script that ranks a watchlist of stocks to highlight the "best buys" —
stocks that have risen recently without swinging wildly to get there.

## How it works

1. Pulls 3 months of daily price history for each ticker via `yfinance`.
2. Computes two numbers per stock over the last ~1 month (21 trading days):
   - **% change** — how much the price moved.
   - **Volatility** — the annualized standard deviation of daily returns
     (how bumpy the ride was).
3. Combines them into a **score**:

   ```
   score = % change / volatility
   ```

   This is a simplified Sharpe-style ratio: it rewards stocks that went up
   without erratic price swings, rather than just rewarding the biggest mover.
4. Prints the top 10 stocks sorted by score, highest first.

## Setup

```bash
python -m venv venv
venv\Scripts\activate   # on Windows
pip install -r requirements.txt
```

## Run

```bash
python best_buys.py
```

## Customizing

- Edit `WATCHLIST` in `best_buys.py` to change which tickers are evaluated.
- Edit `LOOKBACK_DAYS` to change the "1 month" window, or `TOP_N` to show more/fewer results.

## Disclaimer

This is a simple educational momentum/volatility ranking, not financial advice.
