# backend/api/auth.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str


# TEMP: replace later with real DB (Postgres/Mongo)
def verify_user(username, password):
    # You should replace this with DB call
    return username == "admin" and password == "admin123"


@router.post("/login")
def login(req: LoginRequest):

    if verify_user(req.username, req.password):
        return {
            "message": "Login successful",
            "token": "jwt-token-placeholder"
        }

    raise HTTPException(status_code=401, detail="Invalid credentials")