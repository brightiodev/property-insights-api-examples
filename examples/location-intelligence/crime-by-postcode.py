# Get Police UK crime aggregation for a postcode over a recent month window, with percentiles against homes in England or Wales.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/crime-statistics

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/crime/by-postcode",
    params={"postcode": "EC2R 8AH", "months": 3},
    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
    timeout=60,
)
body = response.json()

if not response.ok:
    message = body.get("data", {}).get("error", {}).get("message", response.reason)
    raise SystemExit(f"{response.status_code}: {message}")

print("Credits charged:", response.headers.get("x-credits-charged"))
print(json.dumps(body.get("data", body), indent=2))
