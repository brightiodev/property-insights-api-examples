# Get average monthly private rents for a UK local authority, Scottish Broad Rental Market Area, region or country from the ONS Price Index of Private Rents, split by bedrooms (1 to 4+) and property type, with optional monthly history.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/area/rents",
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
