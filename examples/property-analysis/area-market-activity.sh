#!/usr/bin/env bash
# Get sales activity for a postcode district in England or Wales by property type: sales count and median price over the last 12 complete months with year-on-year changes, median price per square foot and square metre, and average holding period from repeat sales.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/market-activity

curl --get "https://propertyinsights.co.uk/api/v1/area/market-activity" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
