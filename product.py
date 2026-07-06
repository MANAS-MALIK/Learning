# product.py

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Product:
    name: str
    product_id: str
    category: str
    price: float
    quantity: int
    created_at: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
