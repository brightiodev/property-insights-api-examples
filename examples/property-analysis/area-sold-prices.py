# Get sold property prices for a postcode area in England or Wales from the complete Land Registry Price Paid dataset.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/area-sold-prices

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/area/sold-prices",
    params={"area": "EC2Y", "limit": 5},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
