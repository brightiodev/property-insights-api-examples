import os
import requests

BASE_URL = "https://propertyinsights.co.uk/api/v1"


def property_valuation(postcode: str, address: str) -> dict:
    response = requests.get(
        f"{BASE_URL}/property/valuation",
        params={"postcode": postcode, "address": address},
        headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
        timeout=30,
    )
    body = response.json()
    if not response.ok:
        message = body.get("data", {}).get("error", {}).get("message", response.reason)
        raise RuntimeError(f"{response.status_code}: {message}")
    return body["data"]


if __name__ == "__main__":
    data = property_valuation("ZZ1 1ZZ", "14 Example Avenue")
    recommended = data["valuation"]["recommended"]
    print(recommended["value"], recommended["confidence"])
