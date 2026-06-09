import argparse
import sys

from bot.client import get_binance_client
from bot.validators import validate_inputs
from bot.orders import place_order, format_order_response
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException, BinanceRequestException


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Binance Futures Testnet — Order Placement CLI",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py --symbol BTCUSDT --side BUY  --type MARKET --quantity 0.01\n"
            "  python main.py --symbol ETHUSDT --side SELL --type LIMIT  --quantity 0.1 --price 3000\n"
            "  python main.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --stop-price 90000\n"
        )
    )

    parser.add_argument(
        "--symbol", "-s",
        required=True,
        type=str,
        help="Trading pair symbol (e.g. BTCUSDT, ETHUSDT)"
    )
    parser.add_argument(
        "--side",
        required=True,
        type=str.upper,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "--type", "-t",
        required=True,
        dest="order_type",
        type=str.upper,
        choices=["MARKET", "LIMIT", "STOP_MARKET"],
        help="Order type: MARKET, LIMIT, or STOP_MARKET"
    )
    parser.add_argument(
        "--quantity", "-q",
        required=True,
        type=float,
        help="Order quantity in base asset units (e.g. 0.01 for 0.01 BTC)"
    )
    parser.add_argument(
        "--price", "-p",
        type=float,
        default=None,
        help="Limit price — required for LIMIT orders"
    )
    parser.add_argument(
        "--stop-price",
        type=float,
        default=None,
        dest="stop_price",
        help="Stop trigger price — required for STOP_MARKET orders"
    )

    return parser


def print_request_summary(args: argparse.Namespace) -> None:
    print("\n--- Order Request Summary ---")
    print(f"  Symbol     : {args.symbol.upper()}")
    print(f"  Side       : {args.side}")
    print(f"  Type       : {args.order_type}")
    print(f"  Quantity   : {args.quantity}")
    if args.order_type == "LIMIT" and args.price:
        print(f"  Price      : {args.price}")
    if args.order_type == "STOP_MARKET" and args.stop_price:
        print(f"  Stop Price : {args.stop_price}")
    print("-----------------------------\n")


def main():
    parser = build_parser()
    args   = parser.parse_args()

    print_request_summary(args)

    # --- Validate inputs ---
    try:
        validate_inputs(
            symbol     = args.symbol,
            side       = args.side,
            order_type = args.order_type,
            quantity   = args.quantity,
            price      = args.price,
            stop_price = args.stop_price,
        )
    except ValueError as e:
        print(f"\n❌ Validation Error: {e}")
        logger.error(f"Input validation failed: {e}")
        sys.exit(1)

    # --- Initialize client ---
    try:
        client = get_binance_client()
    except ValueError as e:
        print(f"\n❌ Client Error: {e}")
        sys.exit(1)

    # --- Place order ---
    try:
        response = place_order(
            client     = client,
            symbol     = args.symbol,
            side       = args.side,
            order_type = args.order_type,
            quantity   = args.quantity,
            price      = args.price,
            stop_price = args.stop_price,
        )
        print(format_order_response(response))
        print("✅ SUCCESS: Order placed on Binance Futures Testnet.")

    except BinanceAPIException as e:
        print(f"\n❌ FAILED: Binance API rejected the order — {e.message}")
        sys.exit(1)

    except BinanceRequestException as e:
        print(f"\n❌ FAILED: Network error — {e}")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ FAILED: Unexpected error — {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
