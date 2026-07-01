from bot.orders import place_order
from bot.validators import validate_order_input

print("=== Binance Futures Trading Bot ===")

symbol = input("Enter Symbol (Example: BTCUSDT): ").upper()
side = input("BUY or SELL: ").upper()
order_type = input("MARKET or LIMIT: ").upper()
quantity = float(input("Quantity: "))

price = None
if order_type == "LIMIT":
    price = float(input("Price: "))

try:
    symbol, side, order_type, quantity, price = validate_order_input(
        symbol, side, order_type, quantity, price
    )

    response = place_order(symbol, side, order_type, quantity, price)

    print("\n✅ Order Placed Successfully!")
    print(response)

except Exception as e:
    print(f"\n❌ Error: {e}")