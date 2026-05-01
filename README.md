# Binance Bot

A small command-line tool for placing Binance futures orders and viewing order history.

## Requirements

- Python 3.11+
- Binance API key and secret

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Add your Binance credentials to a `.env` file in the project root:

```text
API_KEY=your_binance_api_key
API_SECRET=your_binance_api_secret
```

> The client connects to the Binance futures **testnet** by default.

## Usage

All commands are run from the repository root with `python cli.py`.

### View saved orders

```bash
python cli.py orders
```

### Place a market order

```bash
python cli.py place-order market --symbol ETHUSDT --side BUY --quantity 0.01
```

### Place a limit order

```bash
python cli.py place-order limit --symbol ETHUSDT --side BUY --quantity 0.01 --price 2000
```
## Log File Screenshots

![Screenshot 1](/assets/ss3.png)

![Screenshot 2](/assets/ss1.png)

![Screenshot 3](/assets/ss2.png)

---

## Orders List File Screenshots

![Screenshot 1](/assets/ss4.png)

## Demo Video

The youtube link for the demo video is : https://youtu.be/lZ1kofWWTlE?si=-_964QGbc5BF4Wlf

## Project Structure

| File | Description |
|---|---|
| `cli.py` | Typer CLI entrypoint and commands |
| `bot/orchestrator.py` | Order creation, validation, API call orchestration, and order persistence |
| `bot/client.py` | Binance client creation and order submission |
| `bot/orders.py` | Domain models for request/response objects |
| `bot/validators.py` | Input validation logic |
| `bot/rendering.py` | Console output for orders and status |
| `bot/logging_config.py` | Logging configuration |

## Behavior and Limitations

- Credentials are read from the environment or a `.env` file — the app will not start without them.
- Validation checks that symbol and side are non-empty strings, quantity is positive, and price is provided for limit orders.
- Successful orders are appended to `orders.json` in the project root. If the file is missing or invalid, it is recreated automatically.
- Logs are written to `trading_log.log` in the current working directory.
- Time in force is hardcoded to `GTC` (Good Till Cancelled) for all orders.
- No rate limiting, retries, or concurrent access control for `orders.json` are implemented.