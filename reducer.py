import sys
from collections import defaultdict

current_account = None
counts = defaultdict(int)

def output(account, c):
    print(f"{account}, HighAmount:{c['HighAmoun']}, RapidTxn:{c['RapidTxn']}, ExcessiveLogin:{c['ExcessiveLogin']}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    account, category = line.split("\t")

    if current_account is None:
        current_account = account

    if account != current_account:
        output(current_account, counts)
        counts = defaultdict(int)
        current_account = account

    counts[category] += 1

if current_account:
    output(current_account, counts)

