# Calculate property purchase tax: SDLT for England and Northern Ireland, LTT for Wales, LBTT and ADS for Scotland.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/stamp-duty-land-tax

import json
import os

import requests

response = requests.post(
    "https://propertyinsights.co.uk/api/v1/sdlt/calculate",
    json={"propertyType": "residential", "propertyPrice": 350000, "firstTimeBuyer": False, "higherRate": False, "ukResident": True},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
