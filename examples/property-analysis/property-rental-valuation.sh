#!/usr/bin/env bash
# Estimate the monthly rent for one property in England, Wales or Scotland from ONS rents for the local authority (the Broad Rental Market Area in Scotland), using the bedroom count, property type and floor area from its latest EPC.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/rental-valuation
# Replace the postcode and address with a real property. The placeholder returns an error.

curl --get "https://propertyinsights.co.uk/api/v1/property/rental-valuation" \
  --data-urlencode "postcode=ZZ1 1ZZ" \
  --data-urlencode "address=14 Example Avenue" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
