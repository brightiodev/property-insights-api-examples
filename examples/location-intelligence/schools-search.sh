#!/usr/bin/env bash
# Search nearby schools by postcode in England, Wales and Scotland with phase and type filters.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/schools

curl --get "https://propertyinsights.co.uk/api/v1/schools/search" \
  --data-urlencode "postcode=EC2Y 8BN" \
  --data-urlencode "radius=1" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
