"""Invoice generation and revenue tracking."""

from datetime import date

# In-memory invoice store (keyed by invoice ID)
_invoices = {}
_counter = 1


def _next_id():
    global _counter
    inv_id = f"INV{_counter:04d}"
    _counter += 1
    return inv_id


def create_invoice(customer, line_items):
    """
    Create and store an invoice.

    line_items: list of dicts with keys product_id, name, quantity, unit_price
    Returns the new invoice dict.
    """
    inv_id = _next_id()
    subtotal = sum(item["quantity"] * item["unit_price"] for item in line_items)
    tax = round(subtotal * 0.10, 2)
    total = round(subtotal + tax, 2)

    invoice = {
        "invoice_id": inv_id,
        "customer": customer,
        "date": str(date.today()),
        "line_items": line_items,
        "subtotal": round(subtotal, 2),
        "tax_10pct": tax,
        "total": total,
        "status": "Paid",
    }
    _invoices[inv_id] = invoice
    return invoice


def get_all_invoices():
    return list(_invoices.values())


def revenue_summary():
    """Return total revenue, total tax collected, and invoice count."""
    invoices = get_all_invoices()
    return {
        "invoice_count": len(invoices),
        "total_revenue": round(sum(i["total"] for i in invoices), 2),
        "total_tax": round(sum(i["tax_10pct"] for i in invoices), 2),
    }
