# Binance Futures Testnet Trading Bot

A lightweight Python CLI application to place orders on **Binance Futures Testnet (USDT-M)**.  
Built for the Primetrade.ai Python Developer Intern assignment.

---

## Features

- Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
- Bonus order type: **STOP_MARKET** (stop-loss trigger)
- Supports both **BUY** and **SELL** sides
- Full **CLI interface** via `argparse` with input validation
- Structured code: separate `client`, `orders`, `validators`, and `cli` layers
- **Logging** to both console (INFO+) and `trading_bot.log` (DEBUG+)
- Clean error handling for API errors, network failures, and invalid inputs
- Balance checker utility (`check_balance.py`)

---

## Project Structure

```
tradingbot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client initialization (testnet routing)
│   ├── orders.py          # Order placement logic + response formatter
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logger setup (file + console)
│   └── cli.py             # CLI entry point (argparse)
├── main.py                # App entry point
├── check_balance.py       # Wallet balance utility
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/tradingbot.git
cd tradingbot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

```bash
cp .env.example .env
```

Edit `.env` and paste your **Testnet** API keys:

```
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> **Where to get Testnet keys:**  
> Go to [testnet.binancefuture.com](https://testnet.binancefuture.com) → log in with GitHub → generate API Key from the dashboard.  
> ⚠️ These are **different** from your real Binance API keys.

### 5. Claim Testnet funds

On [testnet.binancefuture.com](https://testnet.binancefuture.com), click **"Reset Asset"** or the faucet button to receive test USDT.

---

## Usage

### Check wallet balance

```bash
python check_balance.py
```

### Place a MARKET order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a LIMIT order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 120000
```

### Place a STOP_MARKET order (bonus)

```bash
python main.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --stop-price 90000
```

### All available flags

| Flag            | Required        | Description                              |
|-----------------|-----------------|------------------------------------------|
| `--symbol`      | ✅ Always       | Trading pair (e.g. `BTCUSDT`)            |
| `--side`        | ✅ Always       | `BUY` or `SELL`                          |
| `--type`        | ✅ Always       | `MARKET`, `LIMIT`, or `STOP_MARKET`      |
| `--quantity`    | ✅ Always       | Quantity in base asset (e.g. `0.01`)     |
| `--price`       | ✅ LIMIT only   | Limit price                              |
| `--stop-price`  | ✅ STOP_MARKET  | Stop trigger price                       |

---

## Sample Output

**MARKET order:**
```
--- Order Request Summary ---
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
-----------------------------

--- Order Response ---
  Order ID     : 3851937245
  Symbol       : BTCUSDT
  Side         : BUY
  Type         : MARKET
  Status       : FILLED
  Orig Qty     : 0.01
  Executed Qty : 0.01
  Avg Price    : 104823.50
----------------------
✅ SUCCESS: Order placed on Binance Futures Testnet.
```

**LIMIT order:**
```
--- Order Request Summary ---
  Symbol     : BTCUSDT
  Side       : SELL
  Type       : LIMIT
  Quantity   : 0.01
  Price      : 120000.0
-----------------------------

--- Order Response ---
  Order ID     : 3851937312
  Symbol       : BTCUSDT
  Side         : SELL
  Type         : LIMIT
  Status       : NEW
  Orig Qty     : 0.01
  Executed Qty : 0
  Avg Price    : 120000.0
----------------------
✅ SUCCESS: Order placed on Binance Futures Testnet.
```

---

## Logging

All activity is logged to `trading_bot.log` in the project root:

- **DEBUG**: full request/response details, validation trace
- **INFO**: order placement confirmations, client init
- **ERROR**: API errors, missing credentials, network failures

Console output shows INFO and above only (no noise).

---

## Assumptions

- Only USDT-M Futures are supported (not COIN-M)
- `timeInForce` for LIMIT orders defaults to `GTC` (Good Till Cancelled)
- Quantity precision must match Binance's symbol rules (e.g. 0.001 BTC minimum for BTCUSDT)
- All credentials are stored in `.env` and never hardcoded

---

## Lightweight Web UI (Bonus)

A Flask-based dashboard is included as the bonus feature.

### Run the UI

```bash
python app.py
```

Then open **http://localhost:5000** in your browser.

### UI Features
- Live wallet balance display with auto-refresh
- Order form with BUY/SELL toggle, order type selector
- Conditional fields (price shown for LIMIT, stop price for STOP_MARKET)
- Order response card showing orderId, status, executedQty, avgPrice
- Balance auto-refreshes after every successful order

---

## Dependencies

| Package          | Version  | Purpose                        |
|------------------|----------|--------------------------------|
| python-binance   | 1.0.19   | Binance REST API wrapper       |
| python-dotenv    | 1.0.1    | Load `.env` credentials        |
| requests         | 2.31.0   | HTTP (used by python-binance)  |
| flask            | 3.0.3    | Lightweight web UI server      |
