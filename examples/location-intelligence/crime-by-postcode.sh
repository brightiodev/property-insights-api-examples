#!/usr/bin/env bash
# Get Police UK crime aggregation for a postcode over a recent month window, with percentiles against homes in England or Wales.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/crime-statistics

curl --get "https://propertyinsights.co.uk/api/v1/crime/by-postcode" \
  --data-urlencode "postcode=EC2R 8AH" \
  --data-urlencode "months=3" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
