from enum import Enum


class OrderSide(Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"


class OrderStatus(Enum):
    FAILED_VALIDATION="FAILED VALIDATION"
    FAILED_API="FAILED BINANCE API"
    FAILED_NETWORK="FAILED NETWORK CALL"
    SUCCESS="SUCCESS"
