# 📦 Order Scraper (BeautifulSoup → CSV)

A small CLI tool that reads a saved orders HTML page, extracts order data, and exports it to CSV.

## ✅ MVP Features

- Read one orders HTML page saved locally (data/input.html)
- Extract each order:
  - id
  - date
  - customer
  - total
  - status
- Save results into CSV (data/orders.csv)
- Print a quick summary:
  - how many orders
  - total revenue (sum of totals)
  - counts by status (optional)

## 📂 Project Structure

- main.py — entry point (load HTML → parse → export → summary)
- scraper.py — BeautifulSoup parsing logic
- storage.py — CSV writing helpers
- data/input.html — saved HTML page to parse
- data/orders.csv — generated CSV output
- README.md

## ▶️ Run

python main.py
