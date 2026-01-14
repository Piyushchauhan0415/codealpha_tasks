"""Simple Stock Portfolio Tracker (CLI).

Features:
- Hardcoded price dictionary for a few tickers.
- User inputs stock ticker and quantity (repeat until blank).
- Shows total investment value and optionally saves result to .txt or .csv.
"""
from typing import Dict


PRICES: Dict[str, float] = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOG": 120.0,
    "MSFT": 320.0,
    "AMZN": 140.0,
}


def prompt_portfolio() -> Dict[str, int]:
    """Prompt user to enter ticker and quantity pairs. Returns dict ticker->quantity."""
    portfolio = {}
    print("Enter your holdings. To finish, press Enter on the ticker prompt.")
    while True:
        ticker = input("Ticker (e.g. AAPL): ").strip().upper()
        if ticker == "":
            break
        qty_str = input("Quantity (integer): ").strip()
        if not qty_str.isdigit():
            print("Quantity must be a positive integer. Try again.")
            continue
        qty = int(qty_str)
        portfolio[ticker] = portfolio.get(ticker, 0) + qty
    return portfolio


def calculate_value(portfolio: Dict[str, int], prices: Dict[str, float]) -> float:
    total = 0.0
    for ticker, qty in portfolio.items():
        price = prices.get(ticker)
        if price is None:
            print(f"Warning: price for {ticker} not found; treated as 0.0")
            continue
        total += price * qty
    return total


def save_result_text(path: str, portfolio: Dict[str, int], prices: Dict[str, float], total: float) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write("Ticker,Quantity,Price,Value\n")
        for t, q in portfolio.items():
            p = prices.get(t, 0.0)
            f.write(f"{t},{q},{p},{p*q}\n")
        f.write(f"TOTAL,,,{total}\n")


def save_result_csv(path: str, portfolio: Dict[str, int], prices: Dict[str, float], total: float) -> None:
    # CSV is same as text here; kept separate for clarity/extension
    save_result_text(path, portfolio, prices, total)


def main() -> None:
    print("Simple Stock Portfolio Tracker")
    portfolio = prompt_portfolio()
    if not portfolio:
        print("No holdings entered. Exiting.")
        return
    total = calculate_value(portfolio, PRICES)
    print("\nHoldings:")
    for t, q in portfolio.items():
        price = PRICES.get(t, 0.0)
        print(f" - {t}: {q} shares @ {price} => {price*q}")
    print(f"\nTotal portfolio value: {total}")

    save = input("Save results? (y/n): ").strip().lower()
    if save == "y":
        fmt = input("Format (txt/csv) [txt]: ").strip().lower() or "txt"
        path = input("Output filename (e.g. portfolio.txt): ").strip()
        if not path:
            path = "portfolio." + ("csv" if fmt == "csv" else "txt")
        if fmt == "csv":
            save_result_csv(path, portfolio, PRICES, total)
        else:
            save_result_text(path, portfolio, PRICES, total)
        print(f"Saved to {path}")


if __name__ == "__main__":
    main()
