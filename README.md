# Binance Futures Testnet Trading Bot

A simple command-line trading bot for the Binance Futures Testnet that allows users to place **Market** and **Limit** orders securely using API credentials stored in environment variables.

---

## Features

* Place **Market Buy/Sell** orders
* Place **Limit Buy/Sell** orders
* Secure API key management using `.env`
* Binance Futures Testnet integration
* Lightweight and easy-to-use CLI interface

---

## Project Structure

```text
trading_bot/
│
├── cli.py                 # Command-line entry point
├── requirements.txt       # Project dependencies
├── .env                   # API credentials (create manually)
├── .gitignore             # Git ignore rules
└── README.md              # Project documentation
```

---

## Prerequisites

Before running the bot, ensure you have:

* Python 3.9+
* Binance Futures Testnet account
* Binance Testnet API Key and Secret

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trading_bot
```

Or extract the project archive and navigate into the project directory.

---

### 2. Create a Virtual Environment

Using a virtual environment is recommended to isolate project dependencies.

#### Windows

```bash
python -m venv venv
.\venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

---

### 4. Create Binance Testnet API Credentials

1. Visit Binance Futures Testnet:
   https://testnet.binancefuture.com

2. Sign in or create an account.

3. Navigate to **API Management**.

4. Generate a new API Key.

5. Enable **Futures Trading Permissions**.

6. Copy the generated:

   * API Key
   * Secret Key

---

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
BINANCE_API_KEY=your_binance_testnet_api_key
BINANCE_API_SECRET=your_binance_testnet_secret
```

> **Important:** Never commit your `.env` file or API credentials to GitHub.

---

## Running the Bot

All trading actions are executed through the command-line interface.

### Market Buy Order

Place an immediate market buy order:

```bash
python cli.py \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.01
```

---

### Market Sell Order

```bash
python cli.py \
  --symbol BTCUSDT \
  --side SELL \
  --type MARKET \
  --quantity 0.01
```

---

### Limit Sell Order

Create a limit sell order that executes only when the market reaches the specified price:

```bash
python cli.py \
  --symbol BTCUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.01 \
  --price 68500
```

---

### Limit Buy Order

```bash
python cli.py \
  --symbol BTCUSDT \
  --side BUY \
  --type LIMIT \
  --quantity 0.01 \
  --price 65000
```

---

## Command Parameters

| Parameter    | Description                      | Example   |
| ------------ | -------------------------------- | --------- |
| `--symbol`   | Trading pair                     | `BTCUSDT` |
| `--side`     | Order side (`BUY` or `SELL`)     | `BUY`     |
| `--type`     | Order type (`MARKET` or `LIMIT`) | `MARKET`  |
| `--quantity` | Asset quantity to trade          | `0.01`    |
| `--price`    | Required for limit orders        | `68500`   |

---

## Example Workflow

1. Create Binance Testnet API credentials.
2. Add credentials to `.env`.
3. Activate the virtual environment.
4. Install dependencies.
5. Execute trading commands through `cli.py`.
6. Verify orders in the Binance Futures Testnet dashboard.

---

## Security Notes

* Store API keys only in the `.env` file.
* Never share or commit API credentials.
* Use Testnet credentials only.
* Do not use Testnet keys on the Binance production environment.

---
