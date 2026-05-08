import argparse
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_side(args.side)
    validate_order_type(args.type)

    if args.type == "LIMIT" and not args.price:
        raise ValueError("LIMIT order requires price")

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\nOrder Successful")
    print(f"Order ID: {response['orderId']}")
    print(f"Status: {response['status']}")
    print(f"Executed Qty: {response['executedQty']}")

except Exception as e:
    print("\nOrder Failed ❌")
    print(str(e))