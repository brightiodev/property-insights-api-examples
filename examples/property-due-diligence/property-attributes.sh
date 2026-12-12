#!/usr/bin/env bash
# Get construction age band, habitable rooms, estimated bathrooms, built form, property type, floor area, mains gas and main fuel from the latest domestic EPC in England, Wales or Scotland, by UPRN or by postcode and address.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/property-attributes
# Replace the postcode and address with a real property. The placeholder returns an error.

curl --get "https://propertyinsights.co.uk/api/v1/property/attributes" \
  --data-urlencode "postcode=ZZ1 1ZZ" \
  --data-urlencode "address=14 Example Avenue" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
