# inventory.py

import logging                                    # Line 1
from product import Product                       # Line 2
from storage import save_inventory, load_inventory  # Line 3

logger = logging.getLogger(__name__)              # Line 4


class Inventory:                                  # Line 5

    def __init__(self):                           # Line 6
        self.products: dict[str, Product] = {}    # Line 7
        self._load()                              # Line 8

    def _load(self):                              # Line 9
        data = load_inventory()                   # Line 10
        for item in data:                         # Line 11
            p = Product(**item)                   # Line 12
            self.products[p.product_id] = p       # Line 13
        logger.info(f"Inventory initialized with {len(self.products)} products.")

    # ── ADD ──────────────────────────────────────
    def add_product(self, product: Product) -> None:       # Line 14
        if product.product_id in self.products:            # Line 15
            raise ValueError(f"Product ID '{product.product_id}' already exists.")  # Line 16
        self.products[product.product_id] = product        # Line 17
        logger.info(f"Added product: {product.name}")      # Line 18

    # ── REMOVE ───────────────────────────────────
    def remove_product(self, product_id: str) -> None:     # Line 19
        if product_id not in self.products:                # Line 20
            raise KeyError(f"Product ID '{product_id}' not found.")  # Line 21
        removed = self.products.pop(product_id)            # Line 22
        logger.info(f"Removed product: {removed.name}")   # Line 23

    # ── UPDATE QUANTITY ───────────────────────────
    def update_quantity(self, product_id: str, quantity: int) -> None:  # Line 24
        if product_id not in self.products:                # Line 25
            raise KeyError(f"Product ID '{product_id}' not found.")
        if quantity < 0:                                   # Line 26
            raise ValueError("Quantity cannot be negative.")
        self.products[product_id].quantity = quantity      # Line 27
        logger.info(f"Updated quantity for '{product_id}' to {quantity}.")

    # ── SEARCH ───────────────────────────────────
    def search_product(self, keyword: str) -> list[Product]:  # Line 28
        keyword = keyword.lower()                             # Line 29
        results = [
            p for p in self.products.values()                # Line 30
            if keyword in p.name.lower() or keyword in p.category.lower()
        ]
        return results                                        # Line 31

    # ── VIEW ALL ─────────────────────────────────
    def get_all_products(self) -> list[Product]:           # Line 32
        return list(self.products.values())                # Line 33

    # ── SAVE ─────────────────────────────────────
    def save(self) -> None:                                # Line 34
        save_inventory(list(self.products.values()))       # Line 35
        logger.info("Inventory saved.")