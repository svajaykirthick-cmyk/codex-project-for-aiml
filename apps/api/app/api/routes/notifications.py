from fastapi import APIRouter

router = APIRouter(prefix="/webhooks", tags=["notifications"])


@router.post("/whatsapp/delivery")
def whatsapp_delivery(payload: dict):
    return {"received": True, "payload": payload}
