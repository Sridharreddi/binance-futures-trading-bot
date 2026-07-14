import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")


def get_client():
    client = Client(
        api_key=API_KEY,
        api_secret=SECRET_KEY,
        testnet=True,
    )

    # Sync with Binance server time
    client.ping()
    client.timestamp_offset = client.get_server_time()["serverTime"] - int(__import__("time").time() * 1000)

    return client