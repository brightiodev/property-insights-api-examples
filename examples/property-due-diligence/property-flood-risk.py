# Screen a property location against open flood zones, flood probability, recorded flooding, flood defences, surface-water, reservoir and coastal erosion mapping, and return the ground height above sea level from OS Terrain 50.
# Cost: 10 credits.
# Docs: https://propertyinsights.co.uk/api-docs/flood-risk

import json
import os

import requests

response = requests.get(
    "https://propertyinsights.co.uk/api/v1/property/flood-risk",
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
