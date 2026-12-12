#!/usr/bin/env bash
# Query UK House Price Index series by region with optional segmentation and metrics filters.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/house-price-index

curl --get "https://propertyinsights.co.uk/api/v1/hpi" \
  --data-urlencode "region=london" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
