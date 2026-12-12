# Find known planning, heritage and nature designations near a postcode or coordinate in England, Wales and Scotland, such as listed buildings, conservation areas, scheduled monuments, SSSIs and national parks.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/planning-constraints

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/planning/constraints",
    params={"postcode": "EC2Y 8BN"},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
