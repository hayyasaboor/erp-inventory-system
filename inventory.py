"""Inventory management — load, query, update, and persist product stock."""

import json
import os

PRODUCTS_PATH = "data/products.json"


def load_products():
    """Load product catalogue from JSON. Returns list of dicts."""
    if not os.path.exists(PRODUCTS_PATH):
        raise FileNotFoundError(f"Products file not found: {PRODUCTS_PATH}")
    with open(PRODUCTS_PATH, encoding="utf-8") as f:
        return json.load(f)


def save_products(products):
    """Persist updated product catalogue back to JSON."""
    with open(PRODUCTS_PATH, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2)


def find_product(products, product_id):
    """Return product dict by ID, or None if not found."""
    return next((p for p in products if p["product_id"] == product_id), None)


def deduct_stock(products, product_id, quantity):
    """
    Reduce stock for a product after a sale.
    Raises ValueError if stock is insufficient.
    """
    product = find_product(products, product_id)
    if product is None:
        raise ValueError(f"Product not found: {product_id}")
    if product["stock"] < quantity:
        raise ValueError(
            f"Insufficient stock for {product['name']}: "
            f"requested {quantity}, available {product['stock']}"
        )
    product["stock"] -= quantity


def get_low_stock(products, threshold=10):
    """Return products where stock is at or below the threshold."""
    return [p for p in products if p["stock"] <= threshold]


def total_inventory_value(products):
    """Calculate total value of current stock across all products."""
    return round(sum(p["unit_price"] * p["stock"] for p in products), 2)
