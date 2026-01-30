import httpx
from app.core.config import settings

BASE_URL = "https://api.pro.coins.ph/openapi/v1"

async def get_rates():
    headers = {"X-COINS-APIKEY": settings.COINS_API_KEY}

    async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
        try:
            response = await client.get(f"{BASE_URL}/exchangeInfo", headers=headers)
            response.raise_for_status()
        except httpx.RequestError as e:
            return {"error": f"Request failed: {str(e)}"}
        except httpx.HTTPStatusError as e:
            return {"error": f"Coins.ph returned HTTP {e.response.status_code}", "body": e.response.text}

        try:
            data = response.json()
        except ValueError:
            data = {"error": "Invalid JSON returned by Coins.ph", "body": response.text}

        return data