# backend/database/crud.py

from sqlalchemy.orm import Session

from database.models import Customer
from database.models import Order
from database.models import Appointment


# ------------------------
# CUSTOMER
# ------------------------

def get_customer_by_phone(db: Session, phone: str):

    return db.query(Customer).filter(
        Customer.phone == phone
    ).first()


def create_customer(db: Session, customer):

    db.add(customer)

    db.commit()

    db.refresh(customer)

    return customer


# ------------------------
# ORDER
# ------------------------

def get_order(db: Session, order_number: str):

    return db.query(Order).filter(
        Order.order_number == order_number
    ).first()


# ------------------------
# APPOINTMENT
# ------------------------

def create_appointment(db: Session, appointment):

    db.add(appointment)

    db.commit()

    db.refresh(appointment)

    return appointment


def get_appointments(db: Session):

    return db.query(Appointment).all()