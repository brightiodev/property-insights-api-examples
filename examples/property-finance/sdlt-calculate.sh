#!/usr/bin/env bash
# Calculate property purchase tax: SDLT for England and Northern Ireland, LTT for Wales, LBTT and ADS for Scotland.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/stamp-duty-land-tax

curl --request POST "https://propertyinsights.co.uk/api/v1/sdlt/calculate" \
  -H "Content-Type: application/json" \
  --data '{"propertyType": "residential", "propertyPrice": 350000, "firstTimeBuyer": false, "higherRate": false, "ukResident": true}' \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
