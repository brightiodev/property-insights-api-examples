#!/usr/bin/env bash
# Get sold prices history with filtering by postcode, type, bedrooms, and price range.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/sold-prices

curl --get "https://propertyinsights.co.uk/api/v1/property/sold-prices" \
  --data-urlencode "postcode=EC2Y 8BN" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
