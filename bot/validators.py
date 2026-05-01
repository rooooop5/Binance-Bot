from bot.enums import OrderSide, OrderType


class InvalidOrderRequestError(ValueError):
    pass

def symbol_validator(symbol:str):
    symbol=symbol.strip().upper()
    if symbol=="":
        raise InvalidOrderRequestError(f"symbol must be not be empty string")

def side_validator(side: str):
    side=side.strip().upper()
    if side=="":
        raise InvalidOrderRequestError(f"side must be not be empty string")
    if side not in [s.value for s in OrderSide] or side=="":
        raise InvalidOrderRequestError(f"side must be a valid str with value {[s.value for s in OrderSide]}")


def quantity_validator(quantity):
    if quantity < 0:
        raise InvalidOrderRequestError(f"quantity must be greater then 0, got {quantity}")


def price_validator(order_type, price):
    if order_type.upper() == OrderType.LIMIT.value and price is None:
        raise InvalidOrderRequestError(f"for order_type: {order_type}, price must be provided")
    if price is not None:
        if price < 0:
            raise InvalidOrderRequestError(f"price must be greater then 0, got {price}")




def order_validator(symbol, side, order_type, quantity, price):
    symbol_validator(symbol)
    side_validator(side)
    quantity_validator(quantity)
    price_validator(order_type, price)
