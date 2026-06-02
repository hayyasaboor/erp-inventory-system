# ERP Sales & Inventory Mini-System

A Python CLI application simulating core ERP business operations — product catalogue management, sales processing, invoice generation, and revenue reporting. Modelled on concepts from Odoo ERP.

## Tech
- Python 3.x · stdlib only (`json`, `os`, `datetime`)

## How to Run

```bash
python main.py
```

Edit the `SALES` list in `main.py` to simulate different transactions. Product data is persisted to `data/products.json` after each run.

## Sample Output

```
==================================================================
                        INVENTORY STATUS
==================================================================
ID        Product             Category      Price    Stock
------------------------------------------------------------------
PRD001    Laptop              Electronics   $850.00      15
PRD004    Standing Desk       Furniture     $350.00      10  ⚠ LOW
...

Total Inventory Value: $38,245.00

==================================================================
                       INVOICES GENERATED
==================================================================

  INV0001  |  TechCorp Solutions  |  2025-01-15
  Item                    Qty   Unit Price   Line Total
  ----------------------------------------------------
  Laptop                    3    $  850.00   $ 2550.00
  Wireless Mouse           10    $   25.00   $  250.00
                                  Subtotal:  $ 2800.00
                                  Tax (10%): $  280.00
                                     Total:  $ 3080.00
  Status: Paid
```

## Project Structure

```
erp-inventory-system/
├── main.py           # Entry point — orchestrates sales flow and reporting
├── inventory.py      # Stock loading, querying, deduction, persistence
├── invoices.py       # Invoice creation and revenue aggregation
└── data/
    └── products.json # Product catalogue (8 products, 2 categories)
```
