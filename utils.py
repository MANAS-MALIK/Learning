# utils.py

import logging                                        # Line 1
import sys                                            # Line 2


def setup_logging() -> None:                          # Line 3
    logging.basicConfig(                              # Line 4
        level=logging.INFO,                           # Line 5
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",  # Line 6
        datefmt="%Y-%m-%d %H:%M:%S",                 # Line 7
        handlers=[                                    # Line 8
            logging.StreamHandler(sys.stdout),        # Line 9
            logging.FileHandler("inventory.log"),     # Line 10
        ]
    )


def print_menu() -> None:                             # Line 11
    print("\n" + "=" * 40)                            # Line 12
    print("       INVENTORY MANAGEMENT SYSTEM")
    print("=" * 40)
    print("  1. Add Product")
    print("  2. Remove Product")
    print("  3. Update Quantity")
    print("  4. Search Product")
    print("  5. View Inventory")
    print("  6. Save Inventory")
    print("  7. Exit")
    print("=" * 40)


def print_product(product) -> None:                   # Line 13
    print(f"""
  ID       : {product.product_id}
  Name     : {product.name}
  Category : {product.category}
  Price    : ${product.price:.2f}
  Quantity : {product.quantity}
  Added    : {product.created_at}
  {'-' * 36}""")


def print_products_table(products: list) -> None:     # Line 14
    if not products:                                  # Line 15
        print("  No products found.")
        return
    header = f"{'ID':<12} {'Name':<20} {'Category':<15} {'Price':>8} {'Qty':>5}"  # Line 16
    print("\n" + "-" * len(header))
    print(header)
    print("-" * len(header))
    for p in products:                                # Line 17
        print(f"{p.product_id:<12} {p.name:<20} {p.category:<15} ${p.price:>7.2f} {p.quantity:>5}")
    print("-" * len(header))