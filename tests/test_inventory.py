"""Unit tests for inventory management."""

import tempfile
import unittest
from pathlib import Path

from backend.inventory_manager import InventoryManager, Product


class InventoryManagerTests(unittest.TestCase):
    def setUp(self):
        self.inventory = InventoryManager(
            [
                Product("MUG-001", "Studio Ceramic Mug", 24.0, 5),
                Product("TOTE-001", "Market Canvas Tote", 32.0, 2),
            ]
        )

    def test_sell_reduces_stock(self):
        remaining = self.inventory.sell("MUG-001", 2)

        self.assertEqual(remaining, 3)

    def test_sell_rejects_insufficient_stock_without_mutating(self):
        with self.assertRaisesRegex(ValueError, "Insufficient stock"):
            self.inventory.sell("TOTE-001", 3)

        self.assertEqual(self.inventory.get_product("TOTE-001").quantity, 2)

    def test_restock_increases_stock(self):
        remaining = self.inventory.restock("TOTE-001", 4)

        self.assertEqual(remaining, 6)

    def test_duplicate_sku_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "SKU already exists"):
            self.inventory.add_product(Product("MUG-001", "Second mug", 12.0, 1))

    def test_json_round_trip(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "inventory.json"
            self.inventory.save(path)
            loaded = InventoryManager.from_json(path)

        self.assertEqual(loaded.get_product("MUG-001"), Product("MUG-001", "Studio Ceramic Mug", 24.0, 5))

    def test_total_inventory_value(self):
        self.assertEqual(self.inventory.total_inventory_value(), 184.0)


if __name__ == "__main__":
    unittest.main()
