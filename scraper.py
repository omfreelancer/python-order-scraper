from __future__ import annotations
from bs4 import BeautifulSoup
import re


def clean_text(value: str) -> str:

    value = value.strip()
    value = re.sub(r"\s+", " ", value)
    return value

def parse_money(value: str) -> float:

    value = value.strip()
    value = re.sub(r"[^0-9.]", "", value)

    if value == "":
        return 0.0

    return float(value)

def parse_orders(html: str) -> list[dict]:

    soup = BeautifulSoup(html, "lxml")

    rows = soup.select("table#orders tbody tr.order")

    orders = []

    for row in rows:
        order_id_cell = row.select_one(".order-id")
        date_cell = row.select_one(".order-date")
        customer_cell = row.select_one(".order-customer")
        total_cell = row.select_one(".order-total")
        status_cell = row.select_one(".order-status")

        order_id = (
            clean_text(order_id_cell.get_text(strip=True))
            if order_id_cell else "MISSING"
        )

        date = (
            clean_text(date_cell.get_text(strip=True))
            if date_cell else "MISSING"
        )

        customer_raw = (
            customer_cell.get_text(" ", strip=True)
            if customer_cell else ""
        )

        customer = clean_text(customer_raw) if customer_raw else "Unknown"


        total = (
            parse_money(total_cell.get_text(" ", strip=True))
            if total_cell else 0.0
        )

        status = (
            clean_text(status_cell.get_text(strip=True)).title()
            if status_cell else "MISSING"
        )

        order = {
            "order_id": order_id,
            "date": date,
            "customer": customer,
            "total": total,
            "status": status,
        }

        orders.append(order)
        

    return orders