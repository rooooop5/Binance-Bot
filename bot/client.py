import os
from dotenv import load_dotenv
from bot.orders import OrderRequest
from bot.logging_config import get_logger
from binance import Client
import json


load_dotenv()


API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

logger=get_logger()

def get_binance_client():
    client = Client(API_KEY, API_SECRET, testnet=True)
    return client


def place_client_order(client,order_request: OrderRequest):
    timeInForce=None
    if order_request.order_type=="LIMIT":
        timeInForce='GTC'
    order = client.futures_create_order(
        symbol=order_request.symbol,
        side=order_request.side,
        type=order_request.order_type,
        quantity=order_request.quantity,
        price=order_request.price,
        timeInForce=timeInForce
    )
    logger.info(f"[RAW API RESPONSE]\n{json.dumps(order,indent=2)}")
    return order