"""Step 8: Sara's approval screen. Run it to approve or refuse each refund that's waiting."""
import csv
from pathlib import Path

WAITING = Path(__file__).parent / "data" / "refunds_waiting.csv"
if not WAITING.exists():
    print("No refunds waiting.")
    raise SystemExit

refunds = list(csv.reader(open(WAITING, newline="")))
for order_id, email, reason in refunds:
    answer = input(f"Refund order {order_id} for {email}? Reason: {reason}  (y/n) ")
    print("Approved. Send the refund in your payment system." if answer == "y" else "Refused. Reply to the customer.")
WAITING.unlink()   # every refund now has an answer
