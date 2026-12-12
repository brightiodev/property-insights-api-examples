# Get gross rental yields by property type for a local authority in England or Wales: ONS average rent x 12 over the median Land Registry sold price for the last 12 complete months.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/area/yields",
    params={"postcode": "M1 1AE"},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
