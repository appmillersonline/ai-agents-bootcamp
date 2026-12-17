"""Sara's shop tools: the Python functions, plus the descriptions the model reads."""
import csv
import json
from pathlib import Path


DATA = Path(__file__).parent / "data"


def rows(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def look_up_order(order_id, email):
    """Find one order, but only if the email matches, so nobody sees someone else's order."""
    for row in rows("orders.csv"):
        if row["order_id"] == order_id.strip("# "):
            if row["email"].lower() != email.strip().lower():
                return {"error": "That email doesn't match this order."}
            return {"item": row["item"], "status": row["status"], "arrives": row["eta"] or "unknown"}
    return {"error": "There's no order with that number."}


def check_stock(item):
    """How many of one product are in stock."""
    for row in rows("inventory.csv"):
        if row["item"].lower() == item.strip().lower():
            return {"item": row["item"], "in_stock": int(row["in_stock"])}
    return {"error": "We don't sell that product."}



def tool(name, description, **params):
    """Describe a tool in the format the model understands. Every parameter is text."""
    return {"type": "function", "function": {"name": name, "description": description, "parameters": {
        "type": "object", "properties": {k: {"type": "string", "description": v} for k, v in params.items()},
        "required": list(params)}}}


TOOLS = [
    tool("look_up_order", "Look up an order's status. You need the order number and the email used for it.",
         order_id="The order number, like 1042", email="The email used for the order"),
    tool("check_stock", "Check how many of one product are in stock.", item="The product name, like Candle trio"),
]
TOOL_MAP = {"look_up_order": look_up_order, "check_stock": check_stock}


def run_tool(call):
    """Run the tool the model asked for, and package the result as a message for the model."""
    arguments = json.loads(call.function.arguments)
    print("Tool:", call.function.name, arguments)
    tool_fn = TOOL_MAP.get(call.function.name)
    result = tool_fn(**arguments) if tool_fn else {"error": "unknown tool"}
    return {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)}
