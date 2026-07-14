import typer

from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

app = typer.Typer()


@app.command()
def trade():
    symbol = input("Enter Symbol (Example: BTCUSDT): ").upper()

    side = validate_side(
        input("Enter Side (BUY/SELL): ")
    )

    order_type = validate_order_type(
        input("Enter Order Type (MARKET/LIMIT): ")
    )

    quantity = validate_quantity(
        input("Enter Quantity: ")
    )

    try:
        if order_type == "MARKET":
            response = place_market_order(
                symbol,
                side,
                quantity
            )
        else:
            price = validate_price(
                input("Enter Price: ")
            )

            response = place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n==============================")
        print("ORDER SUCCESS")
        print("==============================")
        print("Order ID :", response.get("orderId"))
        print("Status   :", response.get("status"))
        print("Executed :", response.get("executedQty"))
        print("Average Price :", response.get("avgPrice"))
        print("==============================")

    except Exception as e:
        print("\n==============================")
        print("ORDER FAILED")
        print("==============================")
        print(e)


if __name__ == "__main__":
    app()