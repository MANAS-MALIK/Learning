# main.py

import logging                                         # Line 1
from inventory import Inventory                        # Line 2
from product import Product                            # Line 3
from utils import setup_logging, print_menu, print_product, print_products_table  # Line 4
import uuid                                            # Line 5

logger = logging.getLogger(__name__)                   # Line 6


def get_input(prompt: str) -> str:                     # Line 7
    return input(prompt).strip()


def handle_add(inventory: Inventory) -> None:          # Line 8
    print("\n-- Add Product --")
    name     = get_input("  Product Name     : ")
    category = get_input("  Category         : ")
    try:
        price    = float(get_input("  Price            : "))   # Line 9
        quantity = int(get_input("  Quantity         : "))     # Line 10
    except ValueError:                                         # Line 11
        print("  ❌ Invalid price or quantity. Use numbers only.")
        return
    product_id = str(uuid.uuid4())[:8]                         # Line 12
    product = Product(                                         # Line 13
        name=name,
        product_id=product_id,
        category=category,
        price=price,
        quantity=quantity
    )
    try:
        inventory.add_product(product)                         # Line 14
        print(f"  ✅ Product '{name}' added with ID: {product_id}")
    except ValueError as e:                                    # Line 15
        print(f"  ❌ {e}")


def handle_remove(inventory: Inventory) -> None:       # Line 16
    print("\n-- Remove Product --")
    product_id = get_input("  Enter Product ID : ")
    try:
        inventory.remove_product(product_id)
        print(f"  ✅ Product '{product_id}' removed.")
    except KeyError as e:
        print(f"  ❌ {e}")


def handle_update(inventory: Inventory) -> None:       # Line 17
    print("\n-- Update Quantity --")
    product_id = get_input("  Enter Product ID : ")
    try:
        quantity = int(get_input("  New Quantity     : "))
        inventory.update_quantity(product_id, quantity)
        print(f"  ✅ Quantity updated.")
    except (ValueError, KeyError) as e:
        print(f"  ❌ {e}")


def handle_search(inventory: Inventory) -> None:       # Line 18
    print("\n-- Search Product --")
    keyword = get_input("  Enter keyword    : ")
    results = inventory.search_product(keyword)
    print(f"\n  Found {len(results)} result(s):")
    print_products_table(results)


def handle_view(inventory: Inventory) -> None:         # Line 19
    print("\n-- View Inventory --")
    products = inventory.get_all_products()
    print(f"  Total products: {len(products)}")
    print_products_table(products)


def main() -> None:                                    # Line 20
    setup_logging()                                    # Line 21
    logger.info("Application started.")
    inventory = Inventory()                            # Line 22

    actions = {                                        # Line 23
        "1": handle_add,
        "2": handle_remove,
        "3": handle_update,
        "4": handle_search,
        "5": handle_view,
    }

    while True:                                        # Line 24
        print_menu()
        choice = get_input("  Enter choice     : ")   # Line 25

        if choice in actions:                          # Line 26
            actions[choice](inventory)
        elif choice == "6":                            # Line 27
            inventory.save()
            print("  ✅ Inventory saved.")
        elif choice == "7":                            # Line 28
            inventory.save()
            print("  👋 Goodbye!")
            logger.info("Application exited.")
            break                                      # Line 29
        else:
            print("  ❌ Invalid choice. Enter 1–7.")


if __name__ == "__main__":                             # Line 30
    main()