import argparse
import sys
import os
from dotenv import load_dotenv

from bot.logging_config import setup_logging
from bot.validators import validate_inputs
from bot.client import BinanceFuturesClient
from bot.orders import OrderManger


load_dotenv()
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def main():
    
    setup_logging()

    parser = argparse.ArgumentParser(description="Primetrade.ai Simplified Binance Futures Bot")
    parser.add_argument("--symbol", required=True, help="Trading Pair, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order Direction")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order Execution Type")
    parser.add_argument("--quantity", required=True, type=float, help="Asset order volume")
    parser.add_argument("--price", type=float, help="Asset value (Required strictly for LIMIT updates)")

    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
    except ValueError as val_err:
        print(f"Input Validation Failure: {val_err}")
        sys.exit(1)
    
    if not API_KEY or not API_SECRET:
        print("Environment Variable Error: Missing BINANCE_API_KEY or BINANCE_API_SECRET in you execution environment")
        sys.exit(1)

    print(f"\n Instantiating Order Request Summary: ")
    print(f"Target: {args.symbol} | Direction : {args.side} | Type: {args.type} | Volume: {args.quantity} | Target Price: {args.price or 'N/A'}")


    try:
        client = BinanceFuturesClient(API_KEY, API_SECRET)
        manager = OrderManger(client)

        response = manager.place_order(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n Order Placed Successfully!")
        print(f"    Order ID:       {response.get('orderId')}")
        print(f"    Status:         {response.get('status')}")
        print(f"    Status:         {response.get('executedQty')}")
        print(f"    Avg Price:      {response.get('avgPrice', 'N/A')}")

    except Exception as run_err:
        print(f"Order Execution Interrupted: {run_err}")
        sys.exit(1)

if __name__ == "__main__":
    main()