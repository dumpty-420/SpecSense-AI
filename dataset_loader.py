import pandas as pd
from typing import List, Dict


def safe_int(val):
    """Safely convert a value to int, returning None if not possible."""
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return None


def safe_float(val):
    """Safely convert a value to float, returning None if not possible."""
    try:
        return float(val)
    except (ValueError, TypeError):
        return None


def load_product_catalog(path: str) -> List[Dict]:
    """Load product catalog from CSV file."""
    df = pd.read_csv(path)
    products = []
    for _, row in df.iterrows():
        products.append({
            "product_id": str(row["product_id"]),
            "name": str(row["name"]),
            "category": str(row["category"]),
            "price": safe_float(row.get("price")),
            "weight_kg": safe_float(row.get("weight_kg")),
            "ram_gb": safe_int(row.get("ram_gb")),
            "storage_gb": safe_int(row.get("storage_gb")),
            "battery_hours": safe_float(row.get("battery_hours")),
            "processor": str(row.get("processor", "")),
            "description": str(row.get("description", "")),
            "tags": str(row.get("tags", "")).split(" ") if pd.notna(row.get("tags")) else [],
            "review_snippet": str(row.get("review_snippet", "")),
        })
    return products


def format_catalog_for_prompt(products: List[Dict]) -> str:
    """Format the product catalog as readable text for the LLM prompt."""
    lines = []
    for p in products:
        lines.append(
            f"ID: {p['product_id']} | Name: {p['name']} | Price: ₹{p['price']} | "
            f"Weight: {p['weight_kg']}kg | RAM: {p['ram_gb']}GB | "
            f"Storage: {p['storage_gb']}GB | Battery: {p['battery_hours']}hrs | "
            f"Processor: {p['processor']} | Tags: {', '.join(p['tags'])} | "
            f"Description: {p['description']} | Review: {p['review_snippet']}"
        )
    return "\n".join(lines)
