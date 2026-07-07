# backend/services/order_service.py

import re

# Temporary data
# Later replace this with database CRUD calls.
orders = {
    "ORD1001": {
        "customer": "John Doe",
        "product": "Laptop",
        "status": "Shipped"
    },
    "ORD1002": {
        "customer": "Jane Smith",
        "product": "Mobile Phone",
        "status": "Delivered"
    },
    "ORD1003": {
        "customer": "David",
        "product": "Headphones",
        "status": "Processing"
    }
}


def extract_order_number(text: str):

    match = re.search(r"ORD\d+", text.upper())

    if match:
        return match.group()

    return None


def get_order_status(user_query: str):

    order_number = extract_order_number(user_query)

    if order_number is None:
        return "Please tell me your order number."

    order = orders.get(order_number)

    if order is None:
        return "I couldn't find that order."

    return (
        f"Order {order_number} "
        f"for {order['product']} "
        f"is currently {order['status']}."
    )