import csv

# Sample prices are hardcoded for this task (values are illustrative).
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 185.00,
}


def get_positive_quantity():
    while True:
        value = input("Enter quantity: ").strip()
        try:
            quantity = int(value)
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            return quantity
        except ValueError:
            print("Please enter a whole number, such as 2 or 10.")


def main():
    portfolio = []
    print("\n=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and sample prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f}")

    while True:
        symbol = input("\nEnter stock symbol (or DONE to finish): ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Stock not found. Choose a symbol from the list.")
            continue

        quantity = get_positive_quantity()
        price = STOCK_PRICES[symbol]
        value = price * quantity
        portfolio.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value
        })
        print(f"Added {quantity} share(s) of {symbol}. Value: ${value:.2f}")

    if not portfolio:
        print("\nNo stocks were added. Nothing to calculate.")
        return

    total = sum(item["value"] for item in portfolio)
    print("\n=== PORTFOLIO SUMMARY ===")
    for item in portfolio:
        print(
            f'{item["symbol"]}: {item["quantity"]} x '
            f'${item["price"]:.2f} = ${item["value"]:.2f}'
        )
    print(f"Total investment value: ${total:.2f}")

    save = input("\nSave this summary to portfolio.csv? (yes/no): ").strip().lower()
    if save in ("yes", "y"):
        with open("portfolio.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file, fieldnames=["symbol", "quantity", "price", "value"]
            )
            writer.writeheader()
            writer.writerows(portfolio)
            writer.writerow({
                "symbol": "TOTAL",
                "quantity": "",
                "price": "",
                "value": total
            })
        print("Portfolio saved successfully to portfolio.csv.")


if __name__ == "__main__":
    main()
