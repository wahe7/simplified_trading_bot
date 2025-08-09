import logging
from config import API_KEY, API_SECRET
from bot import BasicBot

# Setup logging
logging.basicConfig(
    filename='logs/trading.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

bot = BasicBot(API_KEY, API_SECRET, testnet=True)

def main():
    print("\n=== Binance Futures Testnet Trading Bot ===\n")
    symbol = input("Enter trading pair (e.g., BTCUSDT): ").upper()
    side = input("Buy or Sell? ").upper()
    order_type = input("Order type (market/limit): ").lower()
    quantity = float(input("Quantity: "))

    if order_type == "market":
        result = bot.place_market_order(symbol, side, quantity)
    elif order_type == "limit":
        price = float(input("Limit price: "))
        result = bot.place_limit_order(symbol, side, quantity, price)
    else:
        print("Invalid order type.")
        return

    if result:
        print("\n✅ Order placed successfully:")
        print(result)
    else:
        print("\n❌ Order failed. Check logs.")

if __name__ == "__main__":
    main()
