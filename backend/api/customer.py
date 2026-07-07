# backend/api/customer.py

from fastapi import APIRouter, HTTPException

router = APIRouter()

# 🔥 Temporary mock DB (replace with real DB later: PostgreSQL/MongoDB)
customers_db = {
    "CUST1001": {
        "name": "John Doe",
        "phone": "+919999999999",
        "email": "john@example.com",
        "address": "Chennai"
    },
    "CUST1002": {
        "name": "Jane Smith",
        "phone": "+918888888888",
        "email": "jane@example.com",
        "address": "Bangalore"
    }
}

# -----------------------------
# Get customer by ID
# -----------------------------
@router.get("/{customer_id}")
def get_customer(customer_id: str):

    customer = customers_db.get(customer_id)

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return {
        "customer_id": customer_id,
        "data": customer
    }


# -----------------------------
# List all customers
# -----------------------------

@router.get("/")
def get_all_customers():
    return {
        "total_customers": len(customers_db),
        "customers": customers_db
    }

# -----------------------------
# Search customer by phone
# (useful for voice calls)
# -----------------------------
@router.get("/search/phone/{phone}")
def search_by_phone(phone: str):

    for cid, data in customers_db.items():
        if data["phone"] == phone:
            return {
                "customer_id": cid,
                "data": data
            }

    raise HTTPException(
        status_code=404,
        detail="Customer not found with this phone"
    )