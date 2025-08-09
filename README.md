# PrimTrade - Binance Futures Trading Bot

A simple Python-based trading bot for Binance Futures with command-line interface support.

## Features

- **Market Orders**: Execute immediate buy/sell orders at current market price
- **Limit Orders**: Place orders at specific price levels
- **Position Checking**: Monitor current positions for any trading pair
- **Safety Confirmations**: User prompts before opening new positions
- **Logging**: Comprehensive logging of all trading activities
- **Testnet Support**: Safe testing environment using Binance Testnet

## Project Structure

```
primtrade/
├── bot.py              # Core trading bot logic
├── cli.py              # Command-line interface
├── config.py           # Configuration and environment variables
├── requirements.txt    # Python dependencies
├── .env               # API credentials (not included in repo)
├── logs/              # Trading logs directory
└── README.md          # This file
```

## Prerequisites

- Python 3.7+
- Binance Futures account
- Binance API credentials (for testnet or mainnet)

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd primtrade
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   API_KEY=your_binance_api_key
   API_SECRET=your_binance_api_secret
   ```

5. **Create logs directory**
   ```bash
   mkdir logs
   ```

## Configuration

### Getting Binance API Credentials

1. **For Testnet (Recommended for testing)**:
   - Visit [Binance Testnet](https://testnet.binancefuture.com/)
   - Create account and generate API keys
   - No real money involved - safe for testing

2. **For Mainnet (Live trading)**:
   - Visit [Binance](https://www.binance.com/)
   - Go to API Management in your account
   - Create new API key with Futures trading permissions
   - **⚠️ Warning**: This involves real money!

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `API_KEY` | Your Binance API key | Yes |
| `API_SECRET` | Your Binance API secret | Yes |

## Usage

### Command Line Interface

Run the interactive CLI:

```bash
python cli.py
```

The CLI will prompt you for:
- **Trading Pair**: e.g., `BTCUSDT`, `ETHUSDT`
- **Side**: `BUY` or `SELL`
- **Order Type**: `market` or `limit`
- **Quantity**: Amount to trade
- **Price**: (for limit orders only)

### Example Session

```
=== Binance Futures Testnet Trading Bot ===

Enter trading pair (e.g., BTCUSDT): BTCUSDT
Buy or Sell? buy
Order type (market/limit): market
Quantity: 0.001

✅ Order placed successfully:
{'orderId': 123456789, 'symbol': 'BTCUSDT', ...}
```

### Programmatic Usage

```python
from bot import BasicBot
from config import API_KEY, API_SECRET

# Initialize bot
bot = BasicBot(API_KEY, API_SECRET, testnet=True)

# Check current position
position = bot.check_position('BTCUSDT')
print(f"Current BTCUSDT position: {position}")

# Place market order
order = bot.place_market_order('BTCUSDT', 'BUY', 0.001)

# Place limit order
limit_order = bot.place_limit_order('BTCUSDT', 'SELL', 0.001, 45000)
```

## Safety Features

- **Position Confirmation**: Bot asks for confirmation before opening new positions
- **Testnet Default**: Runs on testnet by default to prevent accidental real trades
- **Error Handling**: Comprehensive exception handling for API errors
- **Logging**: All activities logged to `logs/trading.log`

## API Methods

### BasicBot Class

| Method | Description | Parameters |
|--------|-------------|------------|
| `check_position(symbol)` | Get current position amount | `symbol`: Trading pair |
| `place_market_order(symbol, side, quantity)` | Execute market order | `symbol`, `side` (BUY/SELL), `quantity` |
| `place_limit_order(symbol, side, quantity, price)` | Place limit order | `symbol`, `side`, `quantity`, `price` |

## Logging

All trading activities are logged to `logs/trading.log` with timestamps:

```
2024-01-10 15:30:45,123 - INFO - Market order placed: {'orderId': 123...}
2024-01-10 15:31:02,456 - ERROR - Error placing order: Insufficient balance
```

## Security Best Practices

- **Never commit `.env` file** to version control
- **Use testnet** for development and testing
- **Limit API permissions** to only what's needed
- **Monitor logs** regularly for suspicious activity
- **Use IP restrictions** on your API keys

## Troubleshooting

### Common Issues

1. **"Invalid API Key"**
   - Check your `.env` file has correct credentials
   - Ensure API key has Futures trading permissions

2. **"Insufficient Balance"**
   - Check your account balance
   - Reduce order quantity

3. **"Symbol not found"**
   - Verify trading pair format (e.g., `BTCUSDT`, not `BTC-USDT`)
   - Check if pair exists on Binance Futures

### Debug Mode

Enable debug logging by modifying `cli.py`:

```python
logging.basicConfig(
    level=logging.DEBUG,  # Change from INFO to DEBUG
    # ... rest of config
)
```

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## Disclaimer

⚠️ **Trading Risk Warning**: 
- Cryptocurrency trading involves substantial risk
- This bot is for educational purposes
- Always test on testnet first
- Never trade more than you can afford to lose
- The authors are not responsible for any financial losses

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues:
- Create an issue on GitHub
- Check the logs in `logs/trading.log`
- Verify your API credentials and permissions
