# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 180
}


def show_stocks():
    print("\nAvailable Stocks:")
    print("-" * 30)

    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")


def calculate_portfolio():
    total_investment = 0

    while True:
        show_stocks()

        stock_name = input(
            "\nEnter stock name (or type 'done' to finish): "
        ).upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print("Stock not found. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid whole number.")
            continue

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print("\nStock Details")
        print("-" * 30)
        print("Stock:", stock_name)
        print("Price: $", price)
        print("Quantity:", quantity)
        print("Investment: $", investment)

    print("\n" + "=" * 40)
    print("        PORTFOLIO SUMMARY")
    print("=" * 40)
    print("Total Investment: $", total_investment)
    print("=" * 40)


print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

calculate_portfolio()