import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(base_dir, '.env')
load_dotenv(dotenv_path=env_path)


def get_binance_client() -> Client:
    """
    Initialize and return a Binance Futures Testnet client.
    All URL routing is explicitly pointed at testnet.binancefuture.com.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API keys missing from environment variables.")
        raise ValueError("Missing API credentials. Check your .env file.")

    # testnet=True routes the client to Binance testnet endpoints
    client = Client(api_key, api_secret, testnet=True)

    # Belt-and-suspenders: explicitly override all Futures URLs
    client.FUTURES_URL        = "https://testnet.binancefuture.com/fapi"
    client.FUTURES_DATA_URL   = "https://testnet.binancefuture.com/futures/data"
    client.FUTURES_COIN_URL   = "https://testnet.binancefuture.com/dapi"

    logger.info("Binance Futures Testnet client initialized successfully.")
    return client
