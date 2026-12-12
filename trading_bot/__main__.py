import argparse
import csv
from collections import deque
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


def simulate(path: Path) -> None:
    cash = Decimal("1000")
    shares = 0
    closes = deque(maxlen=5)
    pending_target = 0
    previous_date = None

    with path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            day = date.fromisoformat(row["date"])
            open_price, close = Decimal(row["open"]), Decimal(row["close"])
            if previous_date is not None and day <= previous_date:
                raise ValueError("Dates must be strictly increasing")
            if any(not price.is_finite() or price <= 0 for price in (open_price, close)):
                raise ValueError("Prices must be finite and positive")

            # Execute yesterday's signal at today's opening price.
            if pending_target == 1 and shares == 0 and cash >= open_price:
                cash -= open_price
                shares = 1
                print(f"{day} BUY  1 @ {open_price:.2f}")
            elif pending_target == 0 and shares == 1:
                cash += open_price
                shares = 0
                print(f"{day} SELL 1 @ {open_price:.2f}")

            closes.append(close)
            if len(closes) == closes.maxlen:
                pending_target = int(sum(list(closes)[-3:]) / 3 > sum(closes) / 5)
            previous_date = day

    if previous_date is None:
        raise ValueError("CSV has no price rows")
    print(f"Final equity: {cash + shares * closes[-1]:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate trades on daily price bars")
    parser.add_argument("prices", type=Path, help="CSV with date,open,close columns")
    args = parser.parse_args()
    try:
        simulate(args.prices)
    except (OSError, KeyError, ValueError, InvalidOperation, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
