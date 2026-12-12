#!/usr/bin/env bash
# Get council tax band rates and the full billing authority name for a postcode.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/council-tax

curl --get "https://propertyinsights.co.uk/api/v1/council-tax/lookup" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
