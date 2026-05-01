import typer
from typing import Annotated
from bot.enums import OrderType
from bot.orchestrator import orchestrator
from bot.rendering import show_all_orders


app = typer.Typer()


@app.command()
def orders():
    show_all_orders()

order_app=typer.Typer()
app.add_typer(order_app,name="place-order")


@order_app.command()
def market(
    symbol: Annotated[str, typer.Option("--symbol", "-sy")],
    side: Annotated[str, typer.Option("--side", "-s")],
    quantity: Annotated[float, typer.Option("--quantity", "-q")],
):
    orchestrator(symbol,side,OrderType.MARKET.value,quantity)

@order_app.command()
def limit(
    symbol: Annotated[str, typer.Option("--symbol", "-sy")],
    side: Annotated[str, typer.Option("--side", "-s")],
    quantity: Annotated[float, typer.Option("--quantity", "-q")],
    price:Annotated[float,typer.Option("--price","-p")]
):
    orchestrator(symbol,side,OrderType.LIMIT.value,quantity,price)





if __name__ == "__main__":
    app()
