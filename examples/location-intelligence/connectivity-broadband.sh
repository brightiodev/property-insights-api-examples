#!/usr/bin/env bash
# Get aggregated Ofcom broadband availability and predicted speed data for a postcode without exposing address-level records.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/broadband

curl --get "https://propertyinsights.co.uk/api/v1/connectivity/broadband" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
