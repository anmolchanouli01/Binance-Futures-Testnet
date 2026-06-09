from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger


def place_order(client: Client, symbol: str, side: str, order_type: str,
                quantity: float, price: float = None,
                stop_price: float = None) -> dict:
    """
    Place a Futures order on Binance Testnet.

    Supports:
      - MARKET  : immediate fill at best available price
      - LIMIT   : fill at specified price (timeInForce=GTC)
      - STOP_MARKET : trigger market order when stopPrice is hit (bonus type)

    Returns the raw API response dict on success.
    Raises on API or network errors after logging them.
    """
    symbol     = symbol.upper()
    side       = side.upper()
    order_type = order_type.upper()

    logger.info(
        f"Placing {order_type} {side} order | symbol={symbol} "
        f"qty={quantity} price={price} stop_price={stop_price}"
    )

    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol   = symbol,
                side     = side,
                type     = "MARKET",
                quantity = quantity,
            )

        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol      = symbol,
                side        = side,
                type        = "LIMIT",
                quantity    = quantity,
                price       = str(price),
                timeInForce = "GTC",   # Good Till Cancelled
            )

        elif order_type == "STOP_MARKET":
            response = client.futures_create_order(
                symbol     = symbol,
                side       = side,
                type       = "STOP_MARKET",
                quantity   = quantity,
                stopPrice  = str(stop_price),
            )

        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        logger.info(f"Order placed successfully. Response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: Status {e.status_code} - {e.message}")
        raise

    except BinanceRequestException as e:
        logger.error(f"Network/Request Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error during order placement: {e}")
        raise


def format_order_response(response: dict) -> str:
    """
    Format the raw API response into a clean, readable summary string.
    """
    order_id     = response.get("orderId", "N/A")
    status       = response.get("status", "N/A")
    symbol       = response.get("symbol", "N/A")
    side         = response.get("side", "N/A")
    order_type   = response.get("type", "N/A")
    executed_qty = response.get("executedQty", "0")
    avg_price    = response.get("avgPrice", response.get("price", "N/A"))
    orig_qty     = response.get("origQty", "N/A")

    lines = [
        "",
        "--- Order Response ---",
        f"  Order ID     : {order_id}",
        f"  Symbol       : {symbol}",
        f"  Side         : {side}",
        f"  Type         : {order_type}",
        f"  Status       : {status}",
        f"  Orig Qty     : {orig_qty}",
        f"  Executed Qty : {executed_qty}",
        f"  Avg Price    : {avg_price}",
        "----------------------",
    ]
    return "\n".join(lines)
