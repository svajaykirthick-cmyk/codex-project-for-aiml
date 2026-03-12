import httpx

from app.core.config import get_settings


async def send_login_success_whatsapp(phone: str) -> dict:
    settings = get_settings()
    if settings.whatsapp_provider_base_url.startswith("https://sandbox"):
        return {"status": "QUEUED", "provider_id": "sandbox-msg"}

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{settings.whatsapp_provider_base_url}/messages",
            headers={"Authorization": f"Bearer {settings.whatsapp_provider_api_key}"},
            json={"to": phone, "template": "login_success"},
        )
        response.raise_for_status()
        return response.json()
