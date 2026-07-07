# backend/api/routes.py

from fastapi import APIRouter

from api.auth import router as auth_router
from api.customer import router as customer_router
from api.orders import router as orders_router
from api.appointments import router as appointment_router
from api.vapi import router as vapi_router

router = APIRouter()


@router.get("/")
def api_home():
    return {"message": "API Layer Running"}


router.include_router(auth_router, prefix="/auth", tags=["Auth"])
router.include_router(customer_router, prefix="/customer", tags=["Customer"])
router.include_router(orders_router, prefix="/orders", tags=["Orders"])
router.include_router(appointment_router, prefix="/appointments", tags=["Appointments"])
router.include_router(vapi_router, prefix="/vapi", tags=["Vapi"])
