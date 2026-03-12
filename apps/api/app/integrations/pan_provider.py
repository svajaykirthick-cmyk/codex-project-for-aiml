import httpx

from app.core.config import get_settings


async def verify_pan(pan_number: str) -> dict:
    settings = get_settings()
    if settings.pan_provider_base_url.startswith("https://sandbox"):
        return {"status": "VERIFIED", "reference": "sandbox-ref"}

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{settings.pan_provider_base_url}/verify",
            headers={"Authorization": f"Bearer {settings.pan_provider_api_key}"},
            json={"pan": pan_number},
        )
        response.raise_for_status()
        return response.json()
