# Estimate the monthly rent for one property in England, Wales or Scotland from ONS rents for the local authority (the Broad Rental Market Area in Scotland), using the bedroom count, property type and floor area from its latest EPC.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rental-valuation
# Replace the postcode and address with a real property. The placeholder returns an error.

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/property/rental-valuation",
    params={"postcode": "ZZ1 1ZZ", "address": "14 Example Avenue"},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
