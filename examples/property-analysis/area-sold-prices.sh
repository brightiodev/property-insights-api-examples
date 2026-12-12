#!/usr/bin/env bash
# Get sold property prices for a postcode area in England or Wales from the complete Land Registry Price Paid dataset.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/area-sold-prices

curl --get "https://propertyinsights.co.uk/api/v1/area/sold-prices" \
  --data-urlencode "area=EC2Y" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
