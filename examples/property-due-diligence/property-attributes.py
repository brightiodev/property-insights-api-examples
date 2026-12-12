# Get construction age band, habitable rooms, estimated bathrooms, built form, property type, floor area, mains gas and main fuel from the latest domestic EPC in England, Wales or Scotland, by UPRN or by postcode and address.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/property-attributes
# Replace the postcode and address with a real property. The placeholder returns an error.

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/property/attributes",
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
