"""Sara's shop tools: the Python functions, plus the descriptions the model reads."""
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import requests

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


def notify(text):
    """Buzz Sara's phone with ntfy. No NTFY_TOPIC in .env? It just prints the message."""
    topic = os.getenv("NTFY_TOPIC")
    if topic:
        requests.post(f"https://ntfy.sh/{topic}", data=text.encode("utf-8"))
    else:
        print("To Sara:", text, file=sys.stderr)   # stderr, so it never mixes with MCP messages in step 9


def open_ticket(email, summary):
    """Save a ticket for Sara to handle in working hours."""
    with open(DATA / "tickets.csv", "a", newline="") as f:
        csv.writer(f).writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), email, summary])
    return {"ticket": "opened", "reply_time": "within one working day"}


def hand_off(email, reason):
    """Pass the customer to Sara right now: her phone buzzes with the reason."""
    notify(f"A customer needs you: {email}. {reason}")
    return {"handed_off": True, "tell_customer": "Sara will reply to you by email today."}


def request_refund(order_id, email, reason):
    """Ask Sara to approve a refund. Nothing is refunded until she says yes in approve.py."""
    with open(DATA / "refunds_waiting.csv", "a", newline="") as f:
        csv.writer(f).writerow([order_id, email, reason])
    notify(f"Refund waiting for your OK: order {order_id}. {reason}")
    return {"refund": "waiting for Sara's approval", "tell_customer": "Sara checks refunds within one working day."}



def tool(name, description, **params):
    """Describe a tool in the format the model understands. Every parameter is text."""
    return {"type": "function", "function": {"name": name, "description": description, "parameters": {
        "type": "object", "properties": {k: {"type": "string", "description": v} for k, v in params.items()},
        "required": list(params)}}}


TOOLS = [
    tool("look_up_order", "Look up an order's status. You need the order number and the email used for it.",
         order_id="The order number, like 1042", email="The email used for the order"),
    tool("check_stock", "Check how many of one product are in stock.", item="The product name, like Candle trio"),
    tool("open_ticket", "Open a ticket for Sara: damaged items, changes, or anything you can't solve.",
         email="The customer's email", summary="What happened and what they want, in one or two sentences"),
    tool("hand_off", "Hand the customer to Sara now, if they ask for a person, are very upset, or it's urgent.",
         email="The customer's email", reason="Why Sara is needed, in one sentence"),
    tool("request_refund", "Ask Sara to approve a refund. Use it for every refund request.",
         order_id="The order number", email="The customer's email", reason="Why they want a refund"),
]
TOOL_MAP = {"look_up_order": look_up_order, "check_stock": check_stock, "open_ticket": open_ticket, "hand_off": hand_off, "request_refund": request_refund}


def run_tool(call):
    """Run the tool the model asked for, and package the result as a message for the model."""
    arguments = json.loads(call.function.arguments)
    print("Tool:", call.function.name, arguments)
    tool_fn = TOOL_MAP.get(call.function.name)
    result = tool_fn(**arguments) if tool_fn else {"error": "unknown tool"}
    return {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)}
