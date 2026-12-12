#!/usr/bin/env bash
# Get gross rental yields by property type for a local authority in England or Wales: ONS average rent x 12 over the median Land Registry sold price for the last 12 complete months.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

curl --get "https://propertyinsights.co.uk/api/v1/area/yields" \
  --data-urlencode "postcode=M1 1AE" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
