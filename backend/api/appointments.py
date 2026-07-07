# backend/api/appointments.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime
import uuid

router = APIRouter()

# 🔥 In-memory DB (replace with real DB later)
appointments_db = {}


# -----------------------------
# Appointment Schema
# -----------------------------
class Appointment(BaseModel):
    customer_id: str
    name: str
    date: str        # format: YYYY-MM-DD
    time: str        # format: HH:MM
    reason: str


# -----------------------------
# Book appointment
# -----------------------------
@router.post("/book")
def book_appointment(app: Appointment):

    appointment_id = str(uuid.uuid4())

    appointment_data = {
        "appointment_id": appointment_id,
        "customer_id": app.customer_id,
        "name": app.name,
        "date": app.date,
        "time": app.time,
        "reason": app.reason,
        "status": "confirmed",
        "created_at": datetime.now().isoformat()
    }

    appointments_db[appointment_id] = appointment_data

    return {
        "message": "Appointment booked successfully",
        "appointment": appointment_data
    }


# -----------------------------
# Get all appointments
# -----------------------------
@router.get("/")
def get_appointments():
    return {
        "total": len(appointments_db),
        "appointments": appointments_db
    }


# -----------------------------
# Get appointment by ID
# -----------------------------
@router.get("/{appointment_id}")
def get_appointment(appointment_id: str):

    appointment = appointments_db.get(appointment_id)

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    return appointment


# -----------------------------
# Cancel appointment
# -----------------------------
@router.delete("/{appointment_id}")
def cancel_appointment(appointment_id: str):

    appointment = appointments_db.get(appointment_id)

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    appointment["status"] = "cancelled"

    return {
        "message": "Appointment cancelled",
        "appointment_id": appointment_id
    }