from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logger.info(
            f"Order request: symbol={symbol}, side={side}, "
            f"type={order_type}, quantity={quantity}, price={price}"
        )

        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        else:
            raise ValueError("Unsupported order type")

        logger.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except BinanceRequestException as e:
        logger.error(f"Binance Request Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise