from pathlib import Path
from collections import Counter

from scraper import parse_orders
from storage import save_orders_to_csv


def main() -> None:
    html = Path("data/input.html").read_text(encoding="utf-8")

    orders = parse_orders(html)

    csv_path = Path("data/orders.csv")
    save_orders_to_csv(orders, csv_path)

    print(f"Saved {len(orders)} orders to {csv_path}")

    total_revenue = sum(order["total"] for order in orders)
    print(f"Total revenue: {total_revenue:.2f}")

    status_counts = Counter(order["status"] for order in orders)

    print("Status breakdown:")
    for status, count in status_counts.items():
        print(f"  {status}: {count}")


if __name__ == "__main__":
    main()