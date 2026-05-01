import json
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from bot.orders import OrderRequest, OrderResponse
from bot.enums import OrderStatus

console = Console()


def show_order(order: OrderRequest):
    content = f"""\
Symbol   : {order.symbol}
Side     : {order.side}
Type     : {order.order_type}
Quantity : {order.quantity}
Price    : {order.price}"""

    console.print(Panel.fit(content, title="Order Summary", border_style="green", padding=(1, 2)))


def show_order_response(order_response: OrderResponse):
    content = f"""\
Order ID        : {order_response.order_id}
Client Order ID : {order_response.client_order_id}
Symbol          : {order_response.symbol}
Side            : {order_response.side}
Type            : {order_response.type}
Status          : {order_response.status}
Quantity        : {order_response.org_qty}
Executed Qty    : {order_response.executed_qty}
Avg Price       : {order_response.avg_price if float(order_response.avg_price) > 0 else "N/A"}
Price           : {order_response.price}
Update Time     : {order_response.update_time}
Time In Force   : {order_response.time_in_force}"""

    console.print(Panel.fit(content, title="Order Response", border_style="cyan", padding=(1, 2)))


def show_message(status: OrderStatus):
    if status.value == OrderStatus.SUCCESS.value:
        content = f"""MESSAGE: Order placed [green]SUCCESSFULLY![/green]
STATUS: [green]SUCCESS[/green]
ERROR REASON: [yellow]N/A[/yellow]"""
        console.print(Panel.fit(content, title="Order Status", border_style="green", padding=(1, 2)))
    else:
        content = f"""MESSAGE: [red]FAILED[/red] to place order!
STATUS: [red]FAILURE[/red]
ERROR REASON:[yellow] {status.value}[/yellow]"""
        console.print(Panel.fit(content, title="Order Status", border_style="red", padding=(1, 2)))


def show_all_orders():
    try:
        with open("orders.json", "r") as f:
            orders = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        orders = None
    if not orders:
        console.print(Panel.fit(f"[yellow]No orders found.[/yellow]",border_style="red",title="Orders",padding=(1,2)))
        return
    table = Table(title="Orders")

    table.add_column("Order ID")
    table.add_column("Client ID")
    table.add_column("Status")
    table.add_column("Symbol")
    table.add_column("Side")
    table.add_column("Type")
    table.add_column("Price")
    table.add_column("Orig Qty")
    table.add_column("Executed Qty")
    table.add_column("Avg Price")
    table.add_column("Update Time")
    table.add_column("Time In Force")
    for order in orders:
        table.add_row(
            str(order["order_id"]),
            str(order["client_order_id"]),
            str(order["status"]),
            str(order["symbol"]),
            str(order["side"]),
            str(order["type"]),
            str(order["price"]),
            str(order["org_qty"]),
            str(order["executed_qty"]),
            str(order["avg_price"]if float(order["avg_price"]) > 0 else "N/A"),
            str(order["update_time"]),
            str(order["time_in_force"]),
        )

    console.print(table)
