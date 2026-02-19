import logging
from bot.client import get_client
from bot.validators import validate_order

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):
    validate_order(symbol, side, order_type, quantity, price)

    try:
        logging.info(f"Placing order: {symbol} {side} {order_type} {quantity}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Error placing order: {e}")
        raise
