#!/usr/bin/env bash
# Generate a property valuation from the valuation model, with HPI and sold comparables breakdowns, extension and renovation scenarios, and confidence scoring.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/property-valuation
# Replace the postcode and address with a real property. The placeholder returns an error.

curl --get "https://propertyinsights.co.uk/api/v1/property/valuation" \
  --data-urlencode "postcode=ZZ1 1ZZ" \
  --data-urlencode "address=14 Example Avenue" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
