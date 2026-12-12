#!/usr/bin/env bash
# Find Great Britain address suggestions from a partial address or full postcode.
# Cost: 0 credits.
# Docs: https://propertyinsights.co.uk/api-docs/address-autocomplete

curl --get "https://propertyinsights.co.uk/api/v1/address/autocomplete" \
  --data-urlencode "query=EC2R 8AH" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
