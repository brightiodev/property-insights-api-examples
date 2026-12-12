#!/usr/bin/env bash
# Get historical Bank of England base rates with optional date filtering.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/bank-rates

curl --get "https://propertyinsights.co.uk/api/v1/bank-rates" \
  --data-urlencode "limit=6" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
