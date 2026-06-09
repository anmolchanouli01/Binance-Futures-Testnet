"""
Utility script to verify testnet wallet balances before placing orders.
Run: python check_balance.py
"""
from bot.client import get_binance_client
from bot.logging_config import logger


def main():
    client = get_binance_client()

    try:
        balances = client.futures_account_balance()

        print("\n--- TESTNET FUTURES WALLET BALANCES ---")
        print(f"{'Asset':<10} {'Wallet Balance':<22} {'Available Balance':<22}")
        print("-" * 56)

        has_balance = False
        for asset in balances:
            wallet    = float(asset.get("balance", 0))
            available = float(asset.get("availableBalance", 0))
            if wallet > 0 or available > 0:
                print(f"{asset['asset']:<10} {wallet:<22.8f} {available:<22.8f}")
                has_balance = True

        if not has_balance:
            print("  (No funded assets found — claim testnet funds at testnet.binancefuture.com)")

        print("-" * 56)

    except Exception as e:
        logger.error(f"Failed to fetch balances: {e}")
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
