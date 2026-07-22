import argparse

from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "symbol",
        help="Trading pair e.g. BTCUSDT"
    )

    parser.add_argument(
        "side",
        help="BUY or SELL"
    )

    parser.add_argument(
        "order_type",
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "quantity",
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        help="Price required for LIMIT order"
    )

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("-------------------------")
        print("Order Request")
        print("-------------------------")
        print("Symbol:", args.symbol)
        print("Side:", side)
        print("Type:", order_type)
        print("Quantity:", quantity)

        if order_type == "MARKET":
            order = place_market_order(
                args.symbol,
                side,
                quantity
            )

        else:
            order = place_limit_order(
                args.symbol,
                side,
                quantity,
                price
            )

        logger.info(order)

        print("-------------------------")
        print("Order Response")
        print("-------------------------")
        print("Order ID:", order.get("orderId"))
        print("Status:", order.get("status"))
        print("Executed Qty:", order.get("executedQty"))
        print("Avg Price:", order.get("avgPrice"))

        print("-------------------------")
        print("SUCCESS")

    except Exception as e:
        logger.error(str(e))
        print("FAILED:", e)


if __name__ == "__main__":
    main()