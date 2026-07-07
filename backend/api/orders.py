# backend/api/orders.py

from fastapi import APIRouter, HTTPException

router = APIRouter()

orders_db = {
    "ORD1001": {
        "customer": "John Doe",
        "product": "Laptop",
        "status": "Shipped",
    },
    "ORD1002": {
        "customer": "Jane Smith",
        "product": "Mobile Phone",
        "status": "Delivered",
    },
    "ORD1003": {
        "customer": "David",
        "product": "Headphones",
        "status": "Processing",
    },
}


@router.get("/")
def list_orders():
    return {
        "total": len(orders_db),
        "orders": orders_db,
    }


@router.get("/{order_id}")
def get_order(order_id: str):
    order = orders_db.get(order_id.upper())

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "order_id": order_id.upper(),
        "data": order,
    }
