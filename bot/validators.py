from bot.logging_config import logger


VALID_SIDES       = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}


def validate_inputs(symbol: str, side: str, order_type: str,
                    quantity: float, price: float = None,
                    stop_price: float = None) -> None:
    """
    Validate all CLI inputs before sending to the API.
    Raises ValueError with a human-readable message on any failure.
    """

    # --- Symbol ---
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g. BTCUSDT).")
    symbol_upper = symbol.upper()
    if not symbol_upper.endswith("USDT"):
        logger.warning(f"Symbol '{symbol_upper}' does not end with USDT — proceeding anyway.")

    # --- Side ---
    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of: {VALID_SIDES}")

    # --- Order type ---
    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of: {VALID_ORDER_TYPES}")

    # --- Quantity ---
    if quantity <= 0:
        raise ValueError(f"Quantity must be a positive number. Got: {quantity}")

    # --- Price (LIMIT orders only) ---
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValueError(f"Price must be a positive number. Got: {price}")

    # --- Stop price (STOP_MARKET orders only) ---
    if order_type.upper() == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("Stop price (--stop-price) is required for STOP_MARKET orders.")
        if stop_price <= 0:
            raise ValueError(f"Stop price must be a positive number. Got: {stop_price}")

    logger.debug(
        f"Validation passed — symbol={symbol_upper}, side={side.upper()}, "
        f"type={order_type.upper()}, qty={quantity}, price={price}, stop_price={stop_price}"
    )
