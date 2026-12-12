#!/usr/bin/env bash
# Get combined census age, household, tenure, bedrooms, ethnicity, religion, qualifications, and occupation data for a postcode: Census 2021 for England and Wales, Scotland's Census 2022 for Scotland.
# Cost: 1 credit.
# Docs: https://propertyinsights.co.uk/api-docs/demographics

curl --get "https://propertyinsights.co.uk/api/v1/area/demographics" \
  --data-urlencode "postcode=EC2Y 8BN" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
