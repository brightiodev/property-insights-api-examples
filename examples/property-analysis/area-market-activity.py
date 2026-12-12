# Get sales activity for a postcode district in England or Wales by property type: sales count and median price over the last 12 complete months with year-on-year changes, median price per square foot and square metre, and average holding period from repeat sales.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/market-activity

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/area/market-activity",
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
