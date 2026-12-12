#!/usr/bin/env bash
# Screen a property location against open flood zones, flood probability, recorded flooding, flood defences, surface-water, reservoir and coastal erosion mapping, and return the ground height above sea level from OS Terrain 50.
# Cost: 10 credits.
# Docs: https://propertyinsights.co.uk/api-docs/flood-risk

curl --get "https://propertyinsights.co.uk/api/v1/property/flood-risk" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
