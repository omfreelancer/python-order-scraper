from __future__ import annotations

import csv
from pathlib import Path


def save_orders_to_csv(orders: list[dict], csv_path: Path) -> None:
    fieldnames = ["order_id", "date", "customer", "total", "status"]

    csv_path.parent.mkdir(parents=True, exist_ok=True)

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(orders)