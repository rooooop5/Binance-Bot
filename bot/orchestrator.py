from binance import BinanceAPIException
from rich import print
import json
import requests
from bot.orders import OrderRequest, OrderResponse
from bot.enums import OrderStatus
from bot.validators import InvalidOrderRequestError
from bot.rendering import show_order, show_order_response, show_message
from bot.client import get_binance_client, place_client_order
from bot.logging_config import get_logger

logger = get_logger()

def create_order_request(symbol, side, order_type, quantity, price):
    try:
        return OrderRequest(symbol, side, order_type, quantity, price)
    except InvalidOrderRequestError as e:
        logger.exception("[TRACEBACK]\n")
        print("[red][ERROR][/red][yellow] ORDER REQUEST INVALID - InvalidOrderRequest:[/yellow]", e)
        show_message(OrderStatus.FAILED_VALIDATION)
        return None

def create_binance_client():
    try:
        return get_binance_client()
    except requests.exceptions.ConnectionError:
        error = "ConnectionError: No internet connection"
        logger.error(error)
        print(f"[red][ERROR][/red][yellow] {error}[/yellow]")
        show_message(OrderStatus.FAILED_NETWORK)
        return None
    
def place_order(client,order_request):
    try:
        return place_client_order(client, order_request)
    except BinanceAPIException as e:
        logger.exception(e)
        print("[red][ERROR][/red][yellow] API REQUEST FAILED - BinanceApiException:[/yellow]", e)
        show_message(OrderStatus.FAILED_API)
        return None
    except requests.exceptions.Timeout:
        error = "Timeout: Request timed out"
        logger.error(error)
        print(f"[red][ERROR][/red][yellow] {error}[/yellow]")
        show_message(OrderStatus.FAILED_NETWORK)
        return None
    except requests.exceptions.RequestException:
        error = "RequestException: API communication failed timed"
        logger.error(error)
        print(f"[red][ERROR][/red][yellow] {error}/yellow]")
        show_message(OrderStatus.FAILED_API)
        return None
    
def save_order(order_response):
    try:
        with open("orders.json", "r") as f:
            orders = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        orders = []

    orders.append(order_response.to_dict())

    with open("orders.json", "w") as f:
        json.dump(orders, f, indent=2)


def orchestrator(symbol, side, order_type, quantity, price=None):
    order_request = create_order_request(symbol, side, order_type, quantity, price)
    if not order_request:
        return
    show_order(order_request)
    binance_client=create_binance_client()
    if not binance_client:
        return
    order_request_dict=place_order(binance_client,order_request)
    if not order_request_dict:
        return
    order_response = OrderResponse(order_request_dict)
    show_order_response(order_response)
    show_message(OrderStatus.SUCCESS)
    save_order(order_response)
    
    
