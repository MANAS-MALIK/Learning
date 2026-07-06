# storage.py

import json
import os
import logging

logger = logging.getLogger(__name__)

STORAGE_FILE = "inventory_data.json"


def save_inventory(products: list) -> None:
    try:
        with open(STORAGE_FILE, "w") as f:
            data = [vars(p) for p in products]
            json.dump(data, f, indent=4)
        logger.info("Inventory saved successfully.")
    except IOError as e:
        logger.error(f"Failed to save inventory: {e}")
        raise


def load_inventory() -> list:
    if not os.path.exists(STORAGE_FILE):
        logger.info("No existing inventory file found. Starting fresh.")
        return []
    try:
        with open(STORAGE_FILE, "r") as f:
            data = json.load(f)
            logger.info(f"Loaded {len(data)} products from file.")
            return data
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Failed to load inventory: {e}")
        return []
