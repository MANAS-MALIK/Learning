# 📦 Inventory Management System

A command-line inventory management application built with **pure Python**.  
Designed to mirror real-world retail/warehouse backend logic and teach core Python concepts
that are directly tested in developer interviews.

---

## 🗂️ Project Structure

```
windsurf-project-2/
├── main.py              → Entry point. Runs the menu loop. Ties everything together.
├── product.py           → Product dataclass. Defines what a single product looks like.
├── inventory.py         → Inventory class. All business logic (add/remove/update/search).
├── storage.py           → File handling. Saves and loads inventory as JSON on disk.
├── utils.py             → Logging setup and display/formatting helpers.
├── .gitignore           → Tells Git what NOT to upload (cache, logs, data files).
└── README.md            → You are here.
```

**Auto-generated at runtime (not committed to Git):**
```
inventory_data.json      → Your saved products (written to disk on Save/Exit)
inventory.log            → Permanent log of every action taken in the app
__pycache__/             → Python's compiled bytecode cache (ignore this)
```

---

## 🌐 Backend vs Frontend — What kind of project is this?

**This project is 100% Backend. There is no Frontend.**

| Term | Meaning | In this project |
|---|---|---|
| **Frontend** | What the user sees — buttons, colors, web pages | ❌ Not here |
| **Backend** | Logic, data processing, storage behind the scenes | ✅ Everything here |
| **CLI** | Command Line Interface — text interaction in terminal | ✅ What we built |

In a full real-world app, the layers look like this:

```
User (Browser)
    ↓
Frontend (React / HTML / CSS)   ← makes things look pretty
    ↓
Backend (Python / Django / Flask) ← THIS PROJECT lives here
    ↓
Database (PostgreSQL / MySQL)   ← in our case: inventory_data.json
```

Think of it like **Amazon's warehouse stock system** — nobody sees a pretty UI,
but all the logic runs behind the scenes tracking what's in stock, what's been sold, etc.
That's exactly what this app does.

---

## 🧠 Where is Data Stored? RAM vs Disk

This is one of the **most fundamental concepts in computing**.

```
┌──────────────────────────────────────────────────────────┐
│                      YOUR COMPUTER                        │
│                                                           │
│    RAM (Memory)                  DISK (Storage)           │
│  ┌──────────────────┐          ┌──────────────────────┐   │
│  │  Fast ⚡          │          │  Slow 🐢              │   │
│  │  Temporary ❌     │          │  Permanent ✅         │   │
│  │  Lost on exit    │          │  Survives restart     │   │
│  │                  │          │                       │   │
│  │  self.products   │  Save──► │  inventory_data.json  │   │
│  │  (dict in RAM)   │  ◄──Load │  (your hard drive)    │   │
│  └──────────────────┘          └──────────────────────┘   │
└──────────────────────────────────────────────────────────┘
```

### In this project specifically:

**RAM — temporary, lives only while app is running:**
```python
# inventory.py
self.products: dict[str, Product] = {}
```
This dictionary is held in RAM. Fast to read/write. But the moment you close the app → gone.

**Disk — permanent, survives restarts:**
- `inventory_data.json` → written by `storage.py` using `json.dump()`
- `inventory.log` → written by `utils.py` using `logging.FileHandler`

### The Save Flow (RAM → Disk):
```
User types "6" (Save)
  → main.py calls inventory.save()
  → inventory.py calls save_inventory(list(self.products.values()))
  → storage.py opens inventory_data.json and writes JSON text
  → Data is now SAFE on disk ✅
```

### The Load Flow (Disk → RAM):
```
User runs: python3 main.py
  → Inventory.__init__() runs automatically
  → calls self._load()
  → storage.py reads inventory_data.json
  → Product objects are created from the JSON data
  → Stored back into self.products dict in RAM
  → App is ready with previous data ✅
```

> **Interview answer:** *"In-memory data structures like dicts are fast but volatile.
> We persist to JSON on disk so data survives between sessions.
> In production, this JSON file would be replaced by a database like PostgreSQL."*

---

## 🚀 How to Run

```bash
# Make sure you are in the project folder
cd /path/to/windsurf-project-2

# No external libraries needed — pure Python 3.9+
python3 main.py
```

You will see:
```
2026-07-06 21:00:32 | INFO | __main__  | Application started.
2026-07-06 21:00:32 | INFO | storage   | No existing inventory file found. Starting fresh.
2026-07-06 21:00:32 | INFO | inventory | Inventory initialized with 0 products.

========================================
       INVENTORY MANAGEMENT SYSTEM
========================================
  1. Add Product
  2. Remove Product
  3. Update Quantity
  4. Search Product
  5. View Inventory
  6. Save Inventory
  7. Exit
========================================
  Enter choice     :
```

---

## 🧭 Features

| # | Feature | Description |
|---|---|---|
| 1 | Add Product | Add a new product with auto-generated unique ID |
| 2 | Remove Product | Delete a product by its ID |
| 3 | Update Quantity | Change stock count for a product |
| 4 | Search Product | Search by name or category (case-insensitive) |
| 5 | View Inventory | Display all products as a formatted table |
| 6 | Save Inventory | Persist inventory to `inventory_data.json` on disk |
| 7 | Exit | Auto-save and quit the app |

---

## 📄 File-by-File Deep Dive

---

### `product.py` — The Data Blueprint

**Purpose:** Defines what a single product looks like. A template/schema.

```python
from dataclasses import dataclass, field
```
- `dataclasses` is a Python **standard library** module (built-in, no install needed).
- `@dataclass` auto-generates `__init__`, `__repr__`, `__eq__` — saves you writing 20+ lines of boilerplate.
- `field` lets you customize individual attributes (e.g. dynamic default values).

```python
from datetime import datetime
```
- Built-in module for working with dates and times.
- Used to **timestamp** when a product was added via `datetime.now()`.

```python
@dataclass
```
- A **decorator** — sits above a class and modifies its behavior.
- Without it: you'd manually write `def __init__(self, name, price, ...)` and `def __repr__(self): ...`
- With it: Python auto-generates all that for you.

```python
class Product:
```
- Defines a **class** — a blueprint for creating product objects.
- A class is like a blank form template. Each product you add is one filled-in copy of that form.

```python
    name: str
    product_id: str
    category: str
    price: float
    quantity: int
```
- **Type hints** — document what data type each attribute should hold.
- `str` = text, `float` = decimal number (e.g. 9.99), `int` = whole number (e.g. 50 units).
- Python does NOT enforce these at runtime — they are for documentation and IDE tooling.
- Interview Q: *"Are type hints enforced in Python?"* → **No. They are hints only.**

```python
    created_at: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
```
- `field(default_factory=...)` — sets a **dynamic default value**.
- Why `default_factory` and NOT `default=datetime.now()`?
  - `default=datetime.now()` is evaluated **once when the class is defined** — every product would get the same timestamp!
  - `default_factory=lambda: datetime.now()` calls the function **fresh each time** a Product is created ✅
- `lambda:` — an anonymous one-line function with no name.
- `strftime("%Y-%m-%d %H:%M:%S")` formats the date as `"2026-07-06 21:00:00"`.

---

### `storage.py` — The Persistence Layer

**Purpose:** Saves products to disk and loads them back. Handles all file I/O.

```python
import json
```
- Built-in module to convert Python objects ↔ JSON text.
- `json.dump()` = Python object → write to file.
- `json.load()` = read from file → Python object.

```python
import os
```
- Operating system utilities.
- `os.path.exists(file)` → checks if a file exists before reading it, preventing crashes.

```python
import logging
logger = logging.getLogger(__name__)
```
- Creates a logger scoped to this module.
- `__name__` is a special Python variable that equals the module name — here `"storage"`.
- So all logs from this file appear as `| storage |` in the output.

```python
STORAGE_FILE = "inventory_data.json"
```
- **Module-level constant** (ALL_CAPS by Python convention).
- Centralised: if you rename the file, change it in one place and the whole app updates.

```python
def save_inventory(products: list) -> None:
```
- `products: list` — type hint saying this expects a list.
- `-> None` — type hint saying this function returns nothing (just writes to disk).

```python
    with open(STORAGE_FILE, "w") as f:
```
- `open(file, mode)` — opens a file. Modes: `"w"` = write (overwrite), `"r"` = read, `"a"` = append.
- `with` = **context manager** — auto-closes the file when the block ends, even if an error occurs.
- Without `with`, you'd have to manually call `f.close()` — and if an error occurred first, the file would stay open (a file handle leak).

```python
        data = [vars(p) for p in products]
```
- `vars(p)` — converts a Product object into a plain Python dict `{"name": "Shirt", "price": 9.99, ...}`.
- JSON cannot serialize custom Python objects directly — it only understands dicts, lists, strings, numbers.
- `[... for p in products]` — **list comprehension**: a concise one-line loop that builds a new list.

```python
        json.dump(data, f, indent=4)
```
- Writes Python list → JSON text into the file `f`.
- `indent=4` = pretty-printed with 4-space indentation (human-readable).

```python
    except IOError as e:
        logger.error(f"Failed to save inventory: {e}")
        raise
```
- `IOError` catches file system errors (full disk, no permission, etc).
- `raise` (with no argument) **re-raises the same exception** after logging — so the caller also knows it failed.

```python
    if not os.path.exists(STORAGE_FILE):
        return []
```
- **Guard clause** — if no file exists yet (first run), return empty list and exit early.
- Cleaner than wrapping everything in `if/else`.

```python
    except (json.JSONDecodeError, IOError) as e:
```
- Catches **two exceptions at once** in one `except` line.
- `json.JSONDecodeError` — file exists but its contents are corrupted/invalid JSON.
- `IOError` — file exists but can't be read (permissions, etc).

---

### `inventory.py` — The Business Logic Layer

**Purpose:** Manages the collection of all products. Every operation (add/remove/search/update) lives here.

```python
class Inventory:
```
- A class that acts as the **manager** of all products.
- Has one main attribute: `self.products` — a dict holding all Product objects in RAM.

```python
    def __init__(self):
        self.products: dict[str, Product] = {}
        self._load()
```
- `__init__` = **constructor** — runs automatically when you write `inv = Inventory()`.
- `self` = reference to the current instance (this specific Inventory object).
- `self.products` = **instance variable** — belongs to this object, not shared between instances.
- `dict[str, Product]` — keys are product IDs (strings), values are Product objects.
- We use a **dict** (not a list) because lookup by ID is **O(1)** — instant regardless of how many products there are. A list would require looping through every item — O(n).
- `self._load()` = immediately load saved data from disk on startup.

```python
    def _load(self):
```
- The `_` prefix is a **Python convention** meaning "private/internal — don't call this from outside the class."
- Python doesn't technically enforce privacy, but this is the agreed-upon signal.

```python
            p = Product(**item)
```
- `item` is a dict like `{"name": "Shirt", "price": 9.99, "product_id": "abc123", ...}`.
- `**item` = **dictionary unpacking** — expands the dict into keyword arguments.
- So `Product(**item)` becomes `Product(name="Shirt", price=9.99, product_id="abc123", ...)`.
- This is one of the **most commonly tested Python patterns** in interviews.

```python
    def add_product(self, product: Product) -> None:
        if product.product_id in self.products:
            raise ValueError(f"Product ID '{product.product_id}' already exists.")
```
- `in` on a dict checks **keys** — O(1) operation.
- `raise ValueError(...)` = **intentionally throw an exception** with a message.
- The exception bubbles up to `main.py` which catches it and shows a friendly error to the user.
- This is how professional Python separates **business logic errors** from **display logic**.

```python
        removed = self.products.pop(product_id)
```
- `dict.pop(key)` removes the key AND **returns the removed value**.
- So we capture it in `removed` to log which product was deleted by name.

```python
    def search_product(self, keyword: str) -> list[Product]:
        keyword = keyword.lower()
        results = [
            p for p in self.products.values()
            if keyword in p.name.lower() or keyword in p.category.lower()
        ]
        return results
```
- `.lower()` on both sides = **case-insensitive** search. "SHIRT" matches "shirt".
- `self.products.values()` = iterate over all Product objects (not keys).
- Filtered list comprehension — `[item for item in collection if condition]` — one of the most interview-tested Python patterns.

---

### `utils.py` — Logging Setup + Display Helpers

**Purpose:** Two responsibilities — configure logging once for the whole app, and provide formatted display functions.

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("inventory.log"),
    ]
)
```
- Called **once** at app startup. Configures logging for the **entire app** — all modules use these settings.
- `level=logging.INFO` — filter: only INFO and above is shown. DEBUG messages are hidden.
  - Levels in order: `DEBUG → INFO → WARNING → ERROR → CRITICAL`
- `format=...` — controls what each log line looks like:
  ```
  2026-07-06 21:00:32 | INFO     | inventory | Added product: Blue Shirt
  ```
- `%(levelname)-8s` → left-align level name in 8 characters so all columns stay aligned.
- `%(name)s` → the module name (from `getLogger(__name__)`) — tells you which file logged this.
- `handlers=[...]` — send logs to **two places simultaneously**:
  - `StreamHandler(sys.stdout)` → prints to terminal in real time.
  - `FileHandler("inventory.log")` → also writes to a permanent log file on disk.

**Why use logging instead of print()?**
- Logging has levels — you can filter by severity.
- Logging writes to files automatically.
- Logging includes timestamps and source info automatically.
- In production code, `print()` is never used — logging is the standard.

```python
f"{'ID':<12} {'Name':<20} {'Price':>8}"
```
- **f-string format specs** for table alignment:
  - `:<12` = left-align, pad to 12 characters wide.
  - `:>8` = right-align, pad to 8 characters wide (good for numbers).
  - Makes every column line up perfectly regardless of text length.

---

### `main.py` — The Entry Point (Controller)

**Purpose:** Ties every module together. Handles user input and routes to the right function.

```python
product_id = str(uuid.uuid4())[:8]
```
- `uuid4()` generates a random universally unique ID like `"a3f9c21b-4d2e-47f1-..."`.
- `[:8]` = slice the first 8 characters → `"a3f9c21b"`.
- This guarantees no two products ever share an ID, even if added at the same millisecond.

```python
    actions = {
        "1": handle_add,
        "2": handle_remove,
        "3": handle_update,
        "4": handle_search,
        "5": handle_view,
    }
    actions[choice](inventory)
```
- **Dispatch dictionary** — functions stored as values in a dict.
- In Python, **functions are first-class objects** — they can be stored in variables, lists, dicts, and passed as arguments.
- `actions[choice](inventory)` — looks up the function and calls it in one line.
- Interview Q: *"How would you avoid a long if/elif chain for menu options?"* → **Use a dispatch dictionary.**

```python
while True:
    ...
    break
```
- Infinite loop = the main app loop. Keeps showing the menu forever.
- `break` is the **only exit** — triggered by choice "7" (Exit).

```python
if __name__ == "__main__":
    main()
```
- **The most asked Python interview question.**
- Every Python file has a `__name__` variable.
- When you **run** a file directly (`python3 main.py`): `__name__ == "__main__"`.
- When a file is **imported** by another module: `__name__ == "main"` (the module name).
- This guard ensures `main()` only runs when the file is executed directly — **not** when imported by another file.
- Without this, importing `main.py` in a test file would launch the entire app.

---

## 🎯 Python Concepts → Interview Questions

| Concept | Where in Project | Interview Question & Answer |
|---|---|---|
| **`@dataclass`** | `product.py` | *"What does `@dataclass` do?"* → Auto-generates `__init__`, `__repr__`, `__eq__` |
| **Type hints** | Every file | *"Are type hints enforced at runtime?"* → No. They are for tooling/documentation only |
| **`__init__` / `self`** | `inventory.py` | *"What is a constructor?"* → Method that runs automatically when object is created |
| **`**kwargs` unpacking** | `inventory.py` | *"What does `**` do?"* → Unpacks a dict as keyword arguments |
| **List comprehension** | `inventory.py` | *"What is a list comprehension?"* → Concise one-line loop that builds a list |
| **`with open()`** | `storage.py` | *"Why use `with` for file handling?"* → Context manager, auto-closes file even on error |
| **`try/except/raise`** | `storage.py`, `main.py` | *"What does `raise` do without arguments?"* → Re-raises the current exception |
| **Logging vs print** | `utils.py` | *"Why use logging over print?"* → Levels, file output, timestamps, professional standard |
| **Dispatch dict** | `main.py` | *"How avoid long if/elif chains?"* → Store functions in a dict |
| **`__name__ == "__main__"`** | `main.py` | Most asked Python question — guards entry point from imports |
| **`vars()`** | `storage.py` | *"How do you convert an object to a dict?"* → `vars(obj)` |
| **`dict` vs `list` for lookup** | `inventory.py` | *"Why use dict?"* → O(1) lookup by key vs O(n) for list |
| **`default_factory`** | `product.py` | *"Why not use `default=datetime.now()`?"* → Evaluated once at class definition, not per instance |
| **Private methods (`_`)** | `inventory.py` | *"What does `_` prefix mean?"* → Convention for internal/private, not enforced by Python |

---

## 🗣️ What to say in Interviews

> *"I built a modular CLI inventory management system in Python using OOP, dataclasses,
> JSON file persistence, exception handling, and the logging module.
> Each concern is separated into its own module — product schema, business logic,
> storage layer, utilities, and entry point — following the Single Responsibility Principle.
> Data lives in RAM during the session as a dictionary for O(1) lookup,
> and gets persisted to disk as JSON on save."*

That one paragraph demonstrates **10+ senior concepts** to an interviewer. 🎯

---

## 📋 Sample Product Entry (in `inventory_data.json`)

```json
{
    "name": "Blue Shirt",
    "product_id": "a3f9c21b",
    "category": "Clothing",
    "price": 19.99,
    "quantity": 50,
    "created_at": "2026-07-06 20:49:00"
}
```

---

## 📁 Generated Files (auto-created, not committed to Git)

| File | Description |
|---|---|
| `inventory_data.json` | Your saved products — written on Save/Exit |
| `inventory.log` | Full log history of every action taken |
| `__pycache__/` | Python compiled bytecode — ignore this |

---

## 🐍 Requirements

- Python **3.9+**
- No third-party packages — 100% Python standard library

---

## 📤 GitHub

This project is part of a Python learning series.  
Repository: [github.com/MANAS-MALIK/Learning](https://github.com/MANAS-MALIK/Learning)