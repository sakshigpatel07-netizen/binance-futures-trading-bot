# Binance Futures Testnet Trading Bot

## Overview

A simplified Python trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

The application provides a command-line interface (CLI) for users to submit trading orders and handles validation, logging, and error management.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- Support BUY and SELL sides
- CLI based user input
- Input validation
- Error handling
- API request/response logging
- Modular project structure

---

## Project Structure
```
trading_bot_assignment/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```
---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Go inside project folder:

```bash
cd trading_bot_assignment
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup
Create a `.env` file:

```env
API_KEY=your_binance_testnet_api_key
API_SECRET=your_binance_testnet_secret_key
```

---

## Running the Bot
### Market Order Example

```bash
python cli.py BTCUSDT BUY MARKET 0.01
```

### Limit Order Example

```bash
python cli.py BTCUSDT BUY LIMIT 0.01 --price 60000
```

---

## Output Example
Example Market Order:
Order ID: 23318010657
Status: NEW

Example Limit Order:
Order ID: 23318145720
Status: NEW
## Logging

All API requests, responses, and errors are stored in:
trading_bot.log

---

## Technologies Used

- Python 3
- Binance Futures Testnet API
- python-binance
- argparse
- python-dotenv

---

## Assumptions

- The bot is designed for Binance Futures Testnet only.
- API credentials are provided through environment variables.
- Users are responsible for valid trading parameters.