# Get sold prices history with filtering by postcode, type, bedrooms, and price range.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/sold-prices

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/property/sold-prices",
    params={"postcode": "EC2Y 8BN", "limit": 5},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
