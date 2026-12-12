#!/usr/bin/env bash
# Retrieve the latest EPC data by postcode or UPRN, with an optional address to narrow postcode result sets.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/epc

curl --get "https://propertyinsights.co.uk/api/v1/epc/search" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
