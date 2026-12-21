import csv
import json
import os
import urllib.error
import urllib.request
from datetime import datetime

CONSTITUENTS_FILE = "constituents.csv"
SUMMARY_FILE = "portfolio_summary.csv"

def load_company_metadata(filepath: str) -> dict:
    """Loads valid tickers, company names, and sectors from constituents.csv."""
    metadata = {}
    if not os.path.exists(filepath):
        return metadata

    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            symbol = row.get("Symbol", "").strip().upper()
            if symbol:
                metadata[symbol] = {
                    "security": row.get("Security", "Unknown"),
                    "sector": row.get("GICS Sector", "Unknown"),
                }
    return metadata

def fetch_live_price(ticker: str) -> float | None:
    """Fetches the latest market price for a ticker using Yahoo Finance's JSON API."""
    # Yahoo Finance uses '-' instead of '.' for class shares (e.g., BRK.B -> BRK-B)
    formatted_ticker = ticker.replace(".", "-")
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{formatted_ticker}?interval=1d&range=1d"
    headers = {"User-Agent": "Mozilla/5.0"}

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
            meta = data["chart"]["result"][0]["meta"]
            return float(meta["regularMarketPrice"])
    except (urllib.error.URLError, KeyError, IndexError, TypeError, ValueError):
        return None

def get_valid_float(prompt: str) -> float:
    """Prompts the user until a positive float is entered."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Value must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please try again.")

def collect_positions(metadata: dict) -> dict:
    """Collects user stock holdings into a dictionary structure."""
    portfolio = {}
    print("\n--- Enter Portfolio Positions ---")
    print("Type 'DONE' as the ticker symbol when finished.\n")

    while True:
        ticker = input("Enter stock ticker symbol (e.g., AAPL, NVDA): ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            continue

        if metadata:
            if ticker in metadata:
                info = metadata[ticker]
                print(f"  Matched: {info['security']} ({info['sector']})")
            else:
                confirm = input(f"  '{ticker}' not found in {CONSTITUENTS_FILE}. Add anyway? (y/n): ").strip().lower()
                if confirm != "y":
                    continue

        buy_price = get_valid_float(f"  Enter buy price per share for {ticker} ($): ")
        quantity = get_valid_float(f"  Enter share quantity for {ticker}: ")

        if ticker in portfolio:
            existing = portfolio[ticker]
            total_shares = existing["quantity"] + quantity
            total_cost = (existing["buy_price"] * existing["quantity"]) + (buy_price * quantity)
            portfolio[ticker]["buy_price"] = total_cost / total_shares
            portfolio[ticker]["quantity"] = total_shares
        else:
            portfolio[ticker] = {
                "security": metadata.get(ticker, {}).get("security", ticker),
                "sector": metadata.get(ticker, {}).get("sector", "N/A"),
                "buy_price": buy_price,
                "quantity": quantity,
            }
        print()

    return portfolio

def evaluate_and_export(portfolio: dict, output_file: str) -> None:
    """Computes market values, gains/losses, displays summary, and writes to CSV."""
    if not portfolio:
        print("No positions entered. Exiting without generating summary.")
        return

    print("\nFetching live market prices...")
    rows = []
    total_invested = 0.0
    total_market_value = 0.0
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for ticker, pos in portfolio.items():
        current_price = fetch_live_price(ticker)
        if current_price is None:
            print(f"  Could not fetch live price for {ticker}.")
            current_price = get_valid_float(f"  Enter current market price manually for {ticker} ($): ")

        invested = pos["buy_price"] * pos["quantity"]
        market_value = current_price * pos["quantity"]
        gain_loss_dollar = market_value - invested
        gain_loss_pct = (gain_loss_dollar / invested) * 100

        total_invested += invested
        total_market_value += market_value

        rows.append({
            "Timestamp": timestamp,
            "Ticker": ticker,
            "Security": pos["security"],
            "Sector": pos["sector"],
            "Quantity": round(pos["quantity"], 4),
            "Buy_Price": round(pos["buy_price"], 2),
            "Current_Price": round(current_price, 2),
            "Invested_Capital": round(invested, 2),
            "Market_Value": round(market_value, 2),
            "Gain_Loss_Dollar": round(gain_loss_dollar, 2),
            "Gain_Loss_Percent": round(gain_loss_pct, 2),
        })

    total_gain_dollar = total_market_value - total_invested
    total_gain_pct = (total_gain_dollar / total_invested) * 100 if total_invested else 0.0

    print("\n" + "=" * 78)
    print(f"{'TICKER':<8} {'QTY':>8} {'BUY ($)':>10} {'CURR ($)':>10} {'VALUE ($)':>12} {'GAIN/LOSS':>14}")
    print("-" * 78)
    for r in rows:
        gl_str = f"{r['Gain_Loss_Percent']:+.2f}%"
        print(
            f"{r['Ticker']:<8} {r['Quantity']:>8.2f} {r['Buy_Price']:>10.2f} "
            f"{r['Current_Price']:>10.2f} {r['Market_Value']:>12.2f} {gl_str:>14}"
        )
    print("=" * 78)
    print(f"Total Invested Capital : ${total_invested:,.2f}")
    print(f"Current Market Value   : ${total_market_value:,.2f}")
    print(f"Total Portfolio Return : ${total_gain_dollar:+,.2f} ({total_gain_pct:+.2f}%)")
    print("=" * 78)

    fieldnames = [
        "Timestamp",
        "Ticker",
        "Security",
        "Sector",
        "Quantity",
        "Buy_Price",
        "Current_Price",
        "Invested_Capital",
        "Market_Value",
        "Gain_Loss_Dollar",
        "Gain_Loss_Percent",
    ]

    with open(output_file, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nPortfolio summary successfully logged to '{output_file}'.")


def main() -> None:
    metadata = load_company_metadata(CONSTITUENTS_FILE)
    if metadata:
        print(f"Loaded {len(metadata)} S&P 500 companies from '{CONSTITUENTS_FILE}'.")
    else:
        print(f"Note: '{CONSTITUENTS_FILE}' not found. Proceeding without S&P 500 metadata validation.")

    portfolio = collect_positions(metadata)
    evaluate_and_export(portfolio, SUMMARY_FILE)


if __name__ == "__main__":
    main()