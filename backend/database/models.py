# backend/database/models.py

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.database import Base


class Customer(Base):

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    phone = Column(String, unique=True)

    email = Column(String)

    address = Column(String)


class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    order_number = Column(String, unique=True)

    customer_phone = Column(String)

    product = Column(String)

    status = Column(String)


class Appointment(Base):

    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)

    customer_name = Column(String)

    date = Column(String)

    time = Column(String)

    reason = Column(String)

    status = Column(String)