# backend/services/appointment_service.py

appointments = []


def book_appointment(user_request: str):

    appointment = {
        "customer": "Unknown",
        "request": user_request,
        "status": "Booked"
    }

    appointments.append(appointment)

    return (
        "Your appointment request has been received. "
        "Our team will contact you shortly to confirm "
        "the date and time."
    )


def list_appointments():

    return appointments