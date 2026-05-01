from bot.validators import order_validator
from bot.logging_config import get_logger

logger = get_logger()

class OrderRequest:
    def __init__(self, symbol, side, order_type, quantity,price=None):
        order_validator(symbol, side, order_type, quantity,price)
        self.symbol = symbol.upper()
        self.side = side.upper()
        self.order_type = order_type.upper()
        self.quantity = quantity
        self.price = price
        self.log_order_request()

    def log_order_request(self):
        log_message = f"[ORDER REQUEST] symbol={self.symbol},side={self.side},order_type={self.order_type},quantity={self.quantity},price={self.price}"
        logger.info(log_message)

    def __repr__(self):
        return f"Order(symbol={self.symbol},side={self.side},order_type={self.order_type},quantity={self.quantity},price={self.price})"


class OrderResponse:
    def __init__(self, response:dict):
        self.order_id = response.get('orderId')
        self.client_order_id = response.get('clientOrderId')
        self.status=response.get('status')
        self.symbol = response.get('symbol')
        self.side = response.get('side')
        self.type = response.get('type')
        self.price = response.get('price')
        self.org_qty = response.get('origQty')
        self.executed_qty = response.get('executedQty')
        self.avg_price = response.get('avgPrice')
        self.update_time = response.get('updateTime')
        self.time_in_force = response.get('timeInForce')

    def to_dict(self):
        return self.__dict__
    
    def __repr__(self):
        return (
            f"OrderResponse("
            f"order_id={self.order_id}, "
            f"client_order_id={self.client_order_id}, "
            f"status={self.status},"
            f"symbol={self.symbol}, "
            f"side={self.side}, "
            f"type={self.type}, "
            f"price={self.price}, "
            f"orig_qty={self.org_qty}, "
            f"executed_qty={self.executed_qty}, "
            f"avg_price={self.avg_price}, "
            f"status={self.status if hasattr(self, 'status') else None}, "
            f"update_time={self.update_time}, "
            f"time_in_force={self.time_in_force}"
            f")"
        )