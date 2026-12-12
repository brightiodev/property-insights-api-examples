# Check a known HM Land Registry title number for title status, document availability and pricing.
# Cost: 25 credits.
# Docs: https://propertyinsights.co.uk/api-docs/land-registry
# Replace AB123456 with a real title number. The placeholder returns an error.

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/land-registry/titles/AB123456",
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
