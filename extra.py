import sys
import logging
from bot.orders import place_order
from bot.logging_config import setup_logging

setup_logging()

def print_header():
    print("\n" + "=" * 55)
    print("🚀 Binance Futures Trading Bot (Testnet)")
    print("=" * 55)


def get_input(prompt, cast_type=str, required=True):
    while True:
        value = input(prompt).strip()

        if required and not value:
            print("❌ This field is required. Please try again.\n")
            continue

        try:
            return cast_type(value)
        except ValueError:
            print("❌ Invalid input type. Please try again.\n")


def choose_option(prompt, options):
    while True:
        print(prompt)
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")

        choice = input("\nSelect option number: ").strip()

        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        else:
            print("❌ Invalid selection. Try again.\n")


def place_trade():
    print("\n📊 New Order\n")

    symbol = get_input("Enter Symbol (e.g. BTCUSDT): ").upper()

    side = choose_option(
        "\nChoose Side:",
        ["BUY", "SELL"]
    )

    order_type = choose_option(
        "\nChoose Order Type:",
        ["MARKET", "LIMIT"]
    )

    quantity = get_input("\nEnter Quantity: ", float)

    price = None
    if order_type == "LIMIT":
        price = get_input("Enter Limit Price: ", float)

    print("\n🔎 Confirm Order")
    print("-" * 40)
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")
    if price:
        print(f"Price    : {price}")
    print("-" * 40)

    confirm = input("Proceed? (y/n): ").lower()

    if confirm != "y":
        print("❌ Order cancelled.\n")
        return

    try:
        print("\n📡 Sending order to exchange...")
        order = place_order(symbol, side, order_type, quantity, price)

        print("\n✅ Order Placed Successfully!")
        print("=" * 40)
        print(f"Order ID     : {order['orderId']}")
        print(f"Status       : {order['status']}")
        print(f"Executed Qty : {order['executedQty']}")
        print("=" * 40)

    except Exception as e:
        print("\n❌ Exchange Error:")
        print(str(e))


def main_menu():
    while True:
        print_header()

        choice = choose_option(
            "\nMain Menu:",
            [
                "Place New Order",
                "Exit"
            ]
        )

        if choice == "Place New Order":
            place_trade()
            input("\nPress Enter to continue...")
        else:
            print("\n👋 Exiting. Goodbye!")
            sys.exit()


if __name__ == "__main__":
    main_menu()
