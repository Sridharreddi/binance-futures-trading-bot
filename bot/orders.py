from binance.enums import *
from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_market_order(symbol, side, quantity):
    try:
        logger.info(f"MARKET | {symbol} | {side} | Qty={quantity}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=quantity
        )

        logger.info(f"SUCCESS | {response}")
        return response

    except Exception as e:
        logger.error(f"MARKET ORDER FAILED: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(f"LIMIT | {symbol} | {side} | Qty={quantity} | Price={price}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

        logger.info(f"SUCCESS | {response}")
        return response

    except Exception as e:
        logger.error(f"LIMIT ORDER FAILED: {e}")
        raise