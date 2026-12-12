# Get historical Bank of England base rates with optional date filtering.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/bank-rates

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/bank-rates",
    params={"limit": 6},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
