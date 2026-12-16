"""Object-oriented inventory operations for the Cloud Retail portfolio."""

from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class Product:
    sku: str
    name: str
    price: float
    quantity: int

    def __post_init__(self):
        if not self.sku.strip():
            raise ValueError("SKU cannot be empty")
        if not self.name.strip():
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")


class InventoryManager:
    """Keep products in memory and optionally load/save them as JSON."""

    def __init__(self, products=None):
        self._products = {}
        for product in products or []:
            self.add_product(product)

    @classmethod
    def from_json(cls, path):
        with Path(path).open(encoding="utf-8") as inventory_file:
            records = json.load(inventory_file)
        return cls(Product(**record) for record in records)

    def save(self, path):
        records = [asdict(product) for product in self.list_products()]
        with Path(path).open("w", encoding="utf-8") as inventory_file:
            json.dump(records, inventory_file, indent=2)
            inventory_file.write("\n")

    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("product must be a Product")
        if product.sku in self._products:
            raise ValueError(f"SKU already exists: {product.sku}")
        self._products[product.sku] = product

    def get_product(self, sku):
        try:
            return self._products[sku]
        except KeyError as error:
            raise KeyError(f"Unknown SKU: {sku}") from error

    def list_products(self):
        return sorted(self._products.values(), key=lambda product: product.sku)

    def restock(self, sku, quantity):
        self._validate_quantity(quantity)
        if quantity == 0:
            raise ValueError("Restock quantity must be greater than zero")
        product = self.get_product(sku)
        product.quantity += quantity
        return product.quantity

    def sell(self, sku, quantity):
        self._validate_quantity(quantity)
        if quantity == 0:
            raise ValueError("Sale quantity must be greater than zero")
        product = self.get_product(sku)
        if quantity > product.quantity:
            raise ValueError(f"Insufficient stock for SKU: {sku}")
        product.quantity -= quantity
        return product.quantity

    def total_inventory_value(self):
        return sum(product.price * product.quantity for product in self._products.values())

    @staticmethod
    def _validate_quantity(quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise TypeError("Quantity must be an integer")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
