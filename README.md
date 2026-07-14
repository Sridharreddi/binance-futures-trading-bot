# Binance Futures Trading Bot (Testnet)

## Overview

A Python CLI application that places MARKET and LIMIT orders on the Binance Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Input validation
- Logging of requests and responses
- Error handling
- Environment variable support using .env

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── logs/
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Sridharreddi/binance-futures-trading-bot.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
API_KEY=your_api_key
SECRET_KEY=your_secret_key
```

## Run

```bash
python cli.py
```

Follow the prompts:

- Symbol
- Side
- Order Type
- Quantity
- Price (for LIMIT orders)

## Example

```
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
```

## Logging

Logs are saved in:

```
logs/trading_bot.log
```

## Assumptions

- Binance Futures Testnet is used.
- API keys are stored in `.env`.
- `.env` is excluded using `.gitignore`.
