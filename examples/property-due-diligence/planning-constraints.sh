#!/usr/bin/env bash
# Find known planning, heritage and nature designations near a postcode or coordinate in England, Wales and Scotland, such as listed buildings, conservation areas, scheduled monuments, SSSIs and national parks.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/planning-constraints

curl --get "https://propertyinsights.co.uk/api/v1/planning/constraints" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
