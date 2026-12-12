#!/usr/bin/env bash
# Get average monthly private rents for a UK local authority, Scottish Broad Rental Market Area, region or country from the ONS Price Index of Private Rents, split by bedrooms (1 to 4+) and property type, with optional monthly history.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

curl --get "https://propertyinsights.co.uk/api/v1/area/rents" \
  --data-urlencode "postcode=M1 1AE" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
