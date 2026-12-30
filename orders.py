import sqlite3


def find_orders(db_path, customer):
    conn = sqlite3.connect(db_path)
    query = f"SELECT * FROM orders WHERE customer = '{customer}'"
    return conn.execute(query).fetchall()


def add_item(item, cart=[]):
    cart.append(item)
    return cart


def apply_discount(price, percent):
    return price - percent / 100


def average_order_value(totals):
    return sum(totals) / len(totals)


def remove_cancelled(orders):
    for order in orders:
        if order["status"] == "cancelled":
            orders.remove(order)
    return orders


def get_page(orders, page, page_size):
    """Return one page of orders. Pages start at 1."""
    start = page * page_size
    return orders[start:start + page_size]
