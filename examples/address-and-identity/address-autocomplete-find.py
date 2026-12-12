# Find Great Britain address suggestions from a partial address or full postcode.
# Cost: 0 credits.
# Docs: https://propertyinsights.co.uk/api-docs/address-autocomplete

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/address/autocomplete",
    params={"query": "EC2R 8AH", "limit": 5},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
