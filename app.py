"""
Flask UI for Binance Futures Testnet Trading Bot.
Run: python app.py  →  opens automatically in your browser.
"""
import threading
import webbrowser
from flask import Flask, render_template, request, jsonify
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import get_binance_client
from bot.validators import validate_inputs
from bot.orders import place_order
from bot.logging_config import logger

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/balance", methods=["GET"])
def get_balance():
    """Return wallet balances as JSON."""
    try:
        client = get_binance_client()
        balances = client.futures_account_balance()
        funded = [
            {
                "asset":     b["asset"],
                "balance":   float(b["balance"]),
                "available": float(b["availableBalance"]),
            }
            for b in balances
            if float(b["balance"]) > 0 or float(b["availableBalance"]) > 0
        ]
        logger.info(f"Balance fetch: {len(funded)} funded assets returned.")
        return jsonify({"success": True, "balances": funded})

    except Exception as e:
        logger.error(f"Balance fetch failed: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/order", methods=["POST"])
def create_order():
    """Accept order form data, validate, place order, return result."""
    data = request.get_json()

    symbol     = data.get("symbol", "").strip().upper()
    side       = data.get("side", "").strip().upper()
    order_type = data.get("order_type", "").strip().upper()
    quantity   = data.get("quantity")
    price      = data.get("price")
    stop_price = data.get("stop_price")

    # Parse numeric fields safely
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        return jsonify({"success": False, "error": "Quantity must be a valid number."}), 400

    price      = float(price)      if price      else None
    stop_price = float(stop_price) if stop_price else None

    # Validate inputs
    try:
        validate_inputs(
            symbol=symbol, side=side, order_type=order_type,
            quantity=quantity, price=price, stop_price=stop_price
        )
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400

    # Place order
    try:
        client   = get_binance_client()
        response = place_order(
            client=client, symbol=symbol, side=side,
            order_type=order_type, quantity=quantity,
            price=price, stop_price=stop_price
        )
        return jsonify({
            "success":       True,
            "order_id":      response.get("orderId"),
            "symbol":        response.get("symbol"),
            "side":          response.get("side"),
            "type":          response.get("type"),
            "status":        response.get("status"),
            "orig_qty":      response.get("origQty"),
            "executed_qty":  response.get("executedQty"),
            "avg_price":     response.get("avgPrice", response.get("price", "—")),
        })

    except BinanceAPIException as e:
        logger.error(f"API error on UI order: {e.message}")
        return jsonify({"success": False, "error": f"Binance API: {e.message}"}), 400

    except BinanceRequestException as e:
        logger.error(f"Network error on UI order: {e}")
        return jsonify({"success": False, "error": f"Network error: {e}"}), 503

    except Exception as e:
        logger.error(f"Unexpected error on UI order: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    url = "http://127.0.0.1:5000"
    print(f"\n🚀 Trading Bot UI starting — opening {url}\n")
    # Open browser after a short delay so Flask is ready
    threading.Timer(1.2, lambda: webbrowser.open(url)).start()
    app.run(debug=False, port=5000)