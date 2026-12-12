#!/usr/bin/env bash
# Find sold comparable properties near a postcode.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/sold-comparables

curl --get "https://propertyinsights.co.uk/api/v1/property/sold-comparables" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
