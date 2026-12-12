#!/usr/bin/env bash
# Get historical UK mortgage rates with optional term, LTV, and date filtering.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/mortgage-rates

curl --get "https://propertyinsights.co.uk/api/v1/mortgage-rates" \
  --data-urlencode "term=2year" \
  --data-urlencode "ltv=75" \
  --data-urlencode "limit=6" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
