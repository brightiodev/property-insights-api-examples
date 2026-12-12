# Get combined census age, household, tenure, bedrooms, ethnicity, religion, qualifications, and occupation data for a postcode: Census 2021 for England and Wales, Scotland's Census 2022 for Scotland.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/demographics

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/area/demographics",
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
