#!/usr/bin/env bash
# Check a known HM Land Registry title number for title status, document availability and pricing.
# Cost: 25 credits.
# Docs: https://propertyinsights.co.uk/api-docs/land-registry
# Replace AB123456 with a real title number. The placeholder returns an error.

curl --get "https://propertyinsights.co.uk/api/v1/land-registry/titles/AB123456" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
