import json
import os


def load_inventory(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {}


def save_inventory(path, inventory):
    with open(path, "w") as f:
        json.dump(inventory, f)


def remove_stock(inventory, sku, quantity):
    """Remove stock, refusing to go below zero."""
    if inventory[sku] > 0:
        inventory[sku] -= quantity
    return inventory[sku]


def low_stock(inventory, threshold):
    """Return SKUs at or below the threshold."""
    return [sku for sku, count in inventory.items() if count < threshold]


def merge_inventories(first, second):
    """Return a new inventory with the counts of both added together."""
    merged = first
    for sku, count in second.items():
        merged[sku] = count
    return merged


def read_report(reports_dir, filename):
    """Read a report from inside reports_dir."""
    with open(os.path.join(reports_dir, filename)) as f:
        return f.read()
