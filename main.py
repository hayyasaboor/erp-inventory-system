"""
ERP Sales & Inventory Mini-System
Simulates core business operations: product catalogue, stock management,
invoice generation, and revenue reporting — modelled on Odoo ERP concepts.
"""

from inventory import (
    load_products,
    save_products,
    find_product,
    deduct_stock,
    get_low_stock,
    total_inventory_value,
)
from invoices import create_invoice, get_all_invoices, revenue_summary


# ---------------------------------------------------------------------------
# Sample sales transactions to simulate
# ---------------------------------------------------------------------------
SALES = [
    {
        "customer": "TechCorp Solutions",
        "orders": [
            {"product_id": "PRD001", "quantity": 3},
            {"product_id": "PRD003", "quantity": 10},
        ],
    },
    {
        "customer": "Green Office Supplies",
        "orders": [
            {"product_id": "PRD002", "quantity": 5},
            {"product_id": "PRD004", "quantity": 2},
        ],
    },
    {
        "customer": "StartHub Lahore",
        "orders": [
            {"product_id": "PRD006", "quantity": 4},
            {"product_id": "PRD007", "quantity": 8},
            {"product_id": "PRD005", "quantity": 6},
        ],
    },
]


def process_sales(products, sales):
    """Process all sales transactions, update stock, and generate invoices."""
    invoices = []
    errors = []
    for sale in sales:
        line_items = []
        for order in sale["orders"]:
            product = find_product(products, order["product_id"])
            if product is None:
                errors.append(f"Unknown product: {order['product_id']}")
                continue
            try:
                deduct_stock(products, order["product_id"], order["quantity"])
                line_items.append({
                    "product_id": product["product_id"],
                    "name": product["name"],
                    "quantity": order["quantity"],
                    "unit_price": product["unit_price"],
                })
            except ValueError as e:
                errors.append(str(e))
        if line_items:
            invoices.append(create_invoice(sale["customer"], line_items))
    return invoices, errors


def print_inventory_report(products):
    print("\n" + "=" * 66)
    print(f"{'INVENTORY STATUS':^66}")
    print("=" * 66)
    print(f"{'ID':<10}{'Product':<20}{'Category':<14}{'Price':>8}  {'Stock':>6}")
    print("-" * 66)
    for p in sorted(products, key=lambda x: x["category"]):
        flag = "  ⚠ LOW" if p["stock"] <= 10 else ""
        print(
            f"{p['product_id']:<10}{p['name']:<20}{p['category']:<14}"
            f"${p['unit_price']:>7.2f}  {p['stock']:>6}{flag}"
        )
    print(f"\nTotal Inventory Value: ${total_inventory_value(products):,.2f}")


def print_invoice_report(invoices):
    print("\n" + "=" * 66)
    print(f"{'INVOICES GENERATED':^66}")
    print("=" * 66)
    for inv in invoices:
        print(f"\n  {inv['invoice_id']}  |  {inv['customer']}  |  {inv['date']}")
        print(f"  {'Item':<22}{'Qty':>5}  {'Unit Price':>10}  {'Line Total':>10}")
        print("  " + "-" * 52)
        for item in inv["line_items"]:
            line_total = item["quantity"] * item["unit_price"]
            print(
                f"  {item['name']:<22}{item['quantity']:>5}  "
                f"${item['unit_price']:>9.2f}  ${line_total:>9.2f}"
            )
        print(f"  {'Subtotal:':>42} ${inv['subtotal']:>9.2f}")
        print(f"  {'Tax (10%):':>42} ${inv['tax_10pct']:>9.2f}")
        print(f"  {'Total:':>42} ${inv['total']:>9.2f}")
        print(f"  Status: {inv['status']}")


def print_revenue_report():
    summary = revenue_summary()
    print("\n" + "=" * 66)
    print(f"{'REVENUE SUMMARY':^66}")
    print("=" * 66)
    print(f"  Invoices Issued  : {summary['invoice_count']}")
    print(f"  Total Revenue    : ${summary['total_revenue']:,.2f}")
    print(f"  Tax Collected    : ${summary['total_tax']:,.2f}")


def print_low_stock_alert(products):
    low = get_low_stock(products, threshold=10)
    if not low:
        print("\n✓ All products sufficiently stocked.")
        return
    print("\n" + "=" * 66)
    print(f"{'LOW STOCK ALERTS':^66}")
    print("=" * 66)
    for p in low:
        print(f"  ⚠  {p['name']} ({p['product_id']}) — only {p['stock']} units remaining")


def main():
    products = load_products()

    print_inventory_report(products)

    invoices, errors = process_sales(products, SALES)

    if errors:
        print("\n⚠ Transaction Errors:")
        for err in errors:
            print(f"  - {err}")

    print_invoice_report(invoices)
    print_revenue_report()
    print_low_stock_alert(products)

    save_products(products)
    print("\n✓ Inventory updated and saved.\n")


if __name__ == "__main__":
    main()
