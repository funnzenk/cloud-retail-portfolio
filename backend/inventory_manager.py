"""
LansingTech Supply - Inventory & Cart Management Engine (v1.0)
Course Alignment: CITP 110 (Python OOP) & CITP 140 (Testability)
"""

from dataclasses import dataclass, asdict
import json
from pathlib import Path
from typing import Dict, List, Optional


MICHIGAN_TAX_RATE = 0.06  # 6% Michigan sales tax


@dataclass
class Product:
    """Represents a single retail inventory item."""
    product_id: int
    sku: str
    name: str
    category: str
    price: float
    stock_quantity: int
    image_url: str
    description: str

    def is_in_stock(self, quantity: int = 1) -> bool:
        """Return True if at least `quantity` units are available."""
        return quantity > 0 and self.stock_quantity >= quantity

    def stock_status(self) -> str:
        """Return a human-readable status matching frontend CSS badges."""
        if self.stock_quantity <= 0:
            return "Out of stock"
        if self.stock_quantity <= 3:
            return f"{self.stock_quantity} left"
        return f"{self.stock_quantity} in stock"


class Inventory:
    """Manages loading, searching, filtering, and persisting products."""

    def __init__(self, data_path: Optional[Path] = None) -> None:
        if data_path is None:
            # Resolve data/inventory.json relative to the repository root
            repo_root = Path(__file__).resolve().parent.parent
            data_path = repo_root / "data" / "inventory.json"
        self.data_path = Path(data_path)
        self.products: Dict[str, Product] = {}
        self.load()

    def load(self) -> None:
        """Load product records from JSON into Product objects keyed by SKU."""
        if not self.data_path.exists():
            raise FileNotFoundError(f"Inventory file not found: {self.data_path}")

        with self.data_path.open("r", encoding="utf-8") as file:
            raw_items = json.load(file)

        self.products = {
            item["sku"]: Product(**item) for item in raw_items
        }

    def save(self) -> None:
        """Persist current inventory state back to JSON."""
        serialized = [asdict(product) for product in self.products.values()]
        with self.data_path.open("w", encoding="utf-8") as file:
            json.dump(serialized, file, indent=2)

    def get_by_sku(self, sku: str) -> Optional[Product]:
        """Retrieve a product by exact SKU (case-insensitive)."""
        return self.products.get(sku.strip().upper())

    def filter_by_category(self, category: str) -> List[Product]:
        """Return all products matching a category (or all if 'All Items')."""
        normalized = category.strip().lower()
        if normalized in ("", "all", "all items"):
            return list(self.products.values())
        return [
            p for p in self.products.values()
            if p.category.lower() == normalized
        ]

    def search(self, query: str) -> List[Product]:
        """Search products by partial SKU, name, or description."""
        term = query.strip().lower()
        if not term:
            return list(self.products.values())
        return [
            p for p in self.products.values()
            if term in p.sku.lower()
            or term in p.name.lower()
            or term in p.description.lower()
        ]


class Cart:
    """Manages customer line items, stock checks, and Michigan tax totals."""

    def __init__(self, inventory: Inventory, tax_rate: float = MICHIGAN_TAX_RATE) -> None:
        self.inventory = inventory
        self.tax_rate = tax_rate
        self.items: Dict[str, int] = {}  # Maps SKU -> quantity in cart

    def add_item(self, sku: str, quantity: int = 1) -> None:
        """Add units of a SKU to the cart if sufficient stock exists."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        product = self.inventory.get_by_sku(sku)
        if product is None:
            raise KeyError(f"SKU not found: {sku}")

        current_qty = self.items.get(product.sku, 0)
        requested_total = current_qty + quantity

        if not product.is_in_stock(requested_total):
            raise ValueError(
                f"Insufficient stock for {product.sku} "
                f"(requested {requested_total}, available {product.stock_quantity})."
            )

        self.items[product.sku] = requested_total

    def remove_item(self, sku: str, quantity: Optional[int] = None) -> None:
        """Remove a specific quantity or the entire line item from the cart."""
        normalized_sku = sku.strip().upper()
        if normalized_sku not in self.items:
            raise KeyError(f"SKU not in cart: {sku}")

        if quantity is None or quantity >= self.items[normalized_sku]:
            del self.items[normalized_sku]
        elif quantity > 0:
            self.items[normalized_sku] -= quantity
        else:
            raise ValueError("Removal quantity must be greater than zero.")

    def subtotal(self) -> float:
        """Calculate pre-tax cart subtotal rounded to 2 decimal places."""
        total = 0.0
        for sku, qty in self.items.items():
            product = self.inventory.get_by_sku(sku)
            if product:
                total += product.price * qty
        return round(total, 2)

    def tax(self) -> float:
        """Calculate Michigan 6% sales tax on the cart subtotal."""
        return round(self.subtotal() * self.tax_rate, 2)

    def total(self) -> float:
        """Calculate final order total including tax."""
        return round(self.subtotal() + self.tax(), 2)

    def checkout(self, persist: bool = True) -> dict:
        """
        Finalize purchase, deduct stock from inventory, and return receipt data.
        Set persist=False during automated unit tests to avoid modifying JSON.
        """
        if not self.items:
            raise ValueError("Cannot checkout with an empty cart.")

        # Validate all stock levels before mutating inventory
        for sku, qty in self.items.items():
            product = self.inventory.get_by_sku(sku)
            if product is None or not product.is_in_stock(qty):
                raise ValueError(f"Stock changed or unavailable for {sku}.")

        receipt = {
            "items": [],
            "subtotal": self.subtotal(),
            "tax": self.tax(),
            "total": self.total(),
        }

        for sku, qty in self.items.items():
            product = self.inventory.get_by_sku(sku)
            product.stock_quantity -= qty
            receipt["items"].append({
                "sku": sku,
                "name": product.name,
                "quantity": qty,
                "unit_price": product.price,
                "line_total": round(product.price * qty, 2),
            })

        if persist:
            self.inventory.save()

        self.items.clear()
        return receipt


if __name__ == "__main__":
    # Quick CLI demonstration of Version 1.0 backend logic
    store_inventory = Inventory()
    print(f"Loaded {len(store_inventory.products)} products from {store_inventory.data_path.name}\n")

    cart = Cart(store_inventory)
    cart.add_item("TECH-KB-001", 1)
    cart.add_item("TECH-DK-014", 2)

    print("Cart Summary:")
    for sku, qty in cart.items.items():
        item = store_inventory.get_by_sku(sku)
        print(f"  - {item.name} ({sku}) x{qty}: ${item.price * qty:.2f}")

    print(f"\nSubtotal: ${cart.subtotal():.2f}")
    print(f"MI Tax (6%): ${cart.tax():.2f}")
    print(f"Total: ${cart.total():.2f}")
