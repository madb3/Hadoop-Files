import sys
from datetime import datetime

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("TransactionID"):
        continue

    try:
        fields = line.split(",")
        transaction_id = fields[0]
        account_id = fields[1]
        transaction_amount = float(fields[2])
        transaction_date = fields[3]
        prev_transaction_date = fields[9]
        transaction_duration = float(fields[14])
        login_attempts = int(fields[15])

    except (ValueError, IndexError):
        continue

    try:
        fmt = "%m-%d-%Y %H:%M"
        t1 = datetime.strptime(transaction_date, fmt)
        t2 = datetime.strptime(prev_transaction_date, fmt)
        time_diff = (t1 - t2).total_seconds()

    except Exception:
        time_diff = float("inf")

    if transaction_amount > 1500:
        print(f"{account_id}\tHighAmount")

    if time_diff < 60:
        print(f"{account_id}\tRapidTxn")

    if login_attempts >= 4 and transaction_duration <= 100:
        print(f"{account_id}\tExcessiveLogin")
