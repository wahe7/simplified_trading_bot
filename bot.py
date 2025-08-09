import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
      self.client = Client(api_key, api_secret, testnet=testnet)
      self.logger = logging.getLogger(__name__)

    def check_position(self, symbol):
      """Returns current position amount for given symbol"""
      positions = self.client.futures_position_information()
      for position in positions:
        if position['symbol'] == symbol:
          return float(position['positionAmt'])
      return 0.0

    def place_market_order(self, symbol, side, quantity):
      try:
        position_amt = self.check_position(symbol)

        if side.upper() == "SELL" and position_amt == 0:
          confirm = input(
              f"You have no {symbol} position. Selling will open a SHORT position. Proceed? (y/n): "
            )
          if confirm.lower() != 'y':
            self.logger.info(f"Sell order for {symbol} cancelled by user.")
            print("Sell order cancelled.")
            return None

        if side.upper() == "BUY" and position_amt == 0:
          confirm = input(
              f"You have no {symbol} short position. Buying will open a LONG position. Proceed? (y/n): "
            )
          if confirm.lower() != 'y':
            self.logger.info(f"Buy order for {symbol} cancelled by user.")
            print("Buy order cancelled.")
            return None

        order = self.client.futures_create_order(
          symbol=symbol,
          side=side.upper(),
          type='MARKET',
          quantity=quantity
        )
        self.logger.info(f"Market order placed: {order}")
        return order

      except (BinanceAPIException, BinanceOrderException) as e:
        self.logger.error(f"Error placing market order: {e}")
        return None

    def place_limit_order(self, symbol, side, quantity, price):
      try:
        order = self.client.futures_create_order(
          symbol=symbol,
          side=side.upper(),
          type='LIMIT',
          timeInForce='GTC',
          quantity=quantity,
          price=price
        )
        self.logger.info(f"Limit order placed: {order}")
        return order

      except (BinanceAPIException, BinanceOrderException) as e:
        self.logger.error(f"Error placing limit order: {e}")
        return None
