"""The same agent in every framework: the prompt and the four tools from core_path/step_06.

Nothing here is new. Each framework file wraps these plain Python functions in its own way,
so you can compare the frameworks like with like.
"""
import functools
import inspect
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "step_06"))
import tools as step6          # noqa: E402  (the step 6 tools, unchanged)
from prompt import PROMPT      # noqa: E402,F401  (the step 6 prompt, unchanged)

_lock = threading.Lock()
QUESTION = "Where is my order 1042? My email is maya@example.com. And is the Candle trio in stock?"


def show(fn):
    """Print every tool call, so you can watch the loop work."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        with _lock:   # some frameworks run tools at the same time; keep each line whole
            print(f"Tool: {fn.__name__} {dict(inspect.signature(fn).bind(*args, **kwargs).arguments)}", flush=True)
        return fn(*args, **kwargs)
    return wrapper


@show
def look_up_order(order_id: str, email: str) -> dict:
    """Look up an order's status. You need the order number and the email used for it."""
    return step6.look_up_order(order_id, email)


@show
def check_stock(item: str) -> dict:
    """Check how many of one product are in stock."""
    return step6.check_stock(item)


@show
def open_ticket(email: str, summary: str) -> dict:
    """Open a ticket for Sara: damaged items, changes, or anything you can't solve."""
    return step6.open_ticket(email, summary)


@show
def hand_off(email: str, reason: str) -> dict:
    """Hand the customer to Sara now, if they ask for a person, are very upset, or it's urgent."""
    return step6.hand_off(email, reason)


TOOLS = [look_up_order, check_stock, open_ticket, hand_off]
