"""
best_buys.py

Ranks a watchlist of stocks by a simple risk-adjusted momentum score:

    score = (1-month % price change) / (annualized volatility)

This favors stocks that went up a lot recently *without* swinging wildly to
get there (similar in spirit to a Sharpe ratio, but using raw price change
instead of excess return over a risk-free rate).
"""

import pandas as pd
import yfinance as yf

# Fixed watchlist: a mix of large, liquid companies across sectors.
# Liquid large-caps have reliable daily price history, which keeps the
# math below simple and avoids noisy data from thinly traded tickers.
WATCHLIST = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA",
    "JPM", "V", "UNH", "HD", "PG", "KO", "XOM", "CVX",
    "JNJ", "WMT", "DIS", "NFLX", "AMD",
]

LOOKBACK_DAYS = 21       # ~1 trading month
HISTORY_PERIOD = "3mo"   # extra buffer so LOOKBACK_DAYS is always available
TOP_N = 10
TRADING_DAYS_PER_YEAR = 252


def score_ticker(ticker: str) -> dict | None:
    """Fetch price history and compute % change, volatility, and score."""
    history = yf.Ticker(ticker).history(period=HISTORY_PERIOD)
    if len(history) < LOOKBACK_DAYS + 1:
        return None  # not enough data to measure a 1-month change

    closes = history["Close"]
    pct_change = (closes.iloc[-1] / closes.iloc[-LOOKBACK_DAYS - 1] - 1) * 100

    # Volatility = how much daily returns bounce around, annualized so it
    # reads as a familiar "yearly swing" percentage.
    daily_returns = closes.pct_change().dropna().tail(LOOKBACK_DAYS)
    volatility = daily_returns.std() * (TRADING_DAYS_PER_YEAR ** 0.5) * 100

    if volatility == 0:
        return None  # avoid divide-by-zero for a flat/illiquid series

    score = pct_change / volatility

    return {
        "Ticker": ticker,
        "1mo % Change": round(pct_change, 2),
        "Volatility %": round(volatility, 2),
        "Score": round(score, 2),
    }


def main():
    rows = []
    for ticker in WATCHLIST:
        try:
            row = score_ticker(ticker)
            if row:
                rows.append(row)
        except Exception as error:
            print(f"Skipping {ticker}: {error}")

    results = pd.DataFrame(rows).sort_values("Score", ascending=False)

    print(f"\nTop {TOP_N} best buys (ranked by risk-adjusted 1-month momentum):\n")
    print(results.head(TOP_N).to_string(index=False))


if __name__ == "__main__":
    main()
