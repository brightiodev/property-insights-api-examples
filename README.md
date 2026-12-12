# Property Insights API examples

Examples for the [Property Insights API](https://propertyinsights.co.uk), a UK property data API. One key covers valuations, Land Registry sold prices and titles, EPC certificates, council tax, planning, flood risk, crime, schools and address lookup.

- Docs: https://propertyinsights.co.uk/docs/getting-started
- API reference: https://propertyinsights.co.uk/api-hub
- OpenAPI 3.1 spec: https://propertyinsights.co.uk/api/v1/openapi.json
- MCP server for AI agents: https://propertyinsights.co.uk/docs/mcp

## Before you start

1. Get an API key from https://propertyinsights.co.uk/pricing. The trial is 14 days with 500 test credits. A card is required.
2. Put the key in an environment variable:

```bash
export PROPERTY_INSIGHTS_API_KEY="your_key"
```

Every request goes to `https://propertyinsights.co.uk/api/v1` with the key in the `x-api-key` header. Most calls cost 1 credit. Failed calls are not charged, and each response reports its cost in the `X-Credits-Charged` header.

## curl

Crime near a postcode, for the last 3 months:

```bash
curl --get "https://propertyinsights.co.uk/api/v1/crime/by-postcode" \
  --data-urlencode "postcode=EC2R 8AH" \
  --data-urlencode "months=3" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
```

```json
{
  "success": true,
  "data": {
    "locationName": "City of London",
    "postcode": "EC2R 8AH",
    "referenceMonth": "2026-09",
    "monthlyTotals": { "2026-08": 2812, "2026-09": 2596 },
    "categoryTotals": [
      { "category": "other-theft", "count": 1038, "percentage": 19.2 }
    ],
    "percentiles": { "total": 99 }
  }
}
```

Sold prices in a postcode district, from HM Land Registry:

```bash
curl --get "https://propertyinsights.co.uk/api/v1/area/sold-prices" \
  --data-urlencode "area=EC2Y" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
```

```json
{
  "success": true,
  "data": {
    "area": "EC2Y",
    "period": "24 months",
    "totalResults": 136,
    "properties": [
      {
        "address": "FLAT 1, EXAMPLE COURT, EXAMPLETON, ZZ1 1ZZ",
        "price": 437500,
        "date": "2026-10-08",
        "propertyType": "F",
        "newBuild": false
      }
    ]
  }
}
```

Address suggestions as a user types. This call is free:

```bash
curl --get "https://propertyinsights.co.uk/api/v1/address/autocomplete" \
  --data-urlencode "query=EC2R 8AH" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"
```

## JavaScript

Node 18 or later, no dependencies. This looks up the attributes recorded for one home. Replace the postcode and address with a real property. The placeholder below returns an error.

```js
const BASE_URL = 'https://propertyinsights.co.uk/api/v1'

async function propertyAttributes(postcode, address) {
  const url = new URL(`${BASE_URL}/property/attributes`)
  url.search = new URLSearchParams({ postcode, address })

  const response = await fetch(url, {
    headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY }
  })
  const body = await response.json()

  if (!response.ok) {
    throw new Error(`${response.status}: ${body?.data?.error?.message || response.statusText}`)
  }
  console.log('Credits charged:', response.headers.get('x-credits-charged'))
  return body.data
}

propertyAttributes('ZZ1 1ZZ', '14 Example Avenue')
  .then(data => console.log(data))
  .catch(error => console.error(error.message))
```

## Python

Python 3.9 or later with `requests`. This gets a sale valuation for one home in England or Wales. Replace the postcode and address with a real property. The placeholder below returns an error.

```python
import os
import requests

BASE_URL = "https://propertyinsights.co.uk/api/v1"


def property_valuation(postcode: str, address: str) -> dict:
    response = requests.get(
        f"{BASE_URL}/property/valuation",
        params={"postcode": postcode, "address": address},
        headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},
        timeout=30,
    )
    body = response.json()
    if not response.ok:
        message = body.get("data", {}).get("error", {}).get("message", response.reason)
        raise RuntimeError(f"{response.status_code}: {message}")
    return body["data"]


if __name__ == "__main__":
    data = property_valuation("ZZ1 1ZZ", "14 Example Avenue")
    recommended = data["valuation"]["recommended"]
    print(recommended["value"], recommended["confidence"])
```

The JavaScript and Python examples are also in the [`examples`](examples) folder.

## Errors

Errors are JSON with a status code and a message:

```json
{
  "statusCode": 404,
  "data": {
    "success": false,
    "error": { "code": "EPC_NOT_FOUND", "message": "No domestic EPC found for this address" }
  }
}
```

| Status | Meaning |
|---|---|
| 400 | A parameter is missing or invalid |
| 401 | The API key is wrong |
| 402 | Not enough credits. `error.code` is `INSUFFICIENT_CREDITS` |
| 404 | Nothing found for that property or area. Not charged. Also returned when no key is sent |
| 422 | The request was valid but no result could be produced, for example a valuation with no sale or floor area data |
| 429 | Over the rate limit for your plan |

## Use it from an AI agent

The MCP server exposes the same data as tools for Claude, Cursor and other MCP clients:

```bash
claude mcp add \
  --transport http \
  propertyinsights \
  https://mcp.propertyinsights.co.uk/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

ChatGPT connects through the OpenAPI spec. See https://propertyinsights.co.uk/docs/chatgpt.

## Coverage

Great Britain. Valuations, sold prices and EPC data cover England and Wales. Council tax covers England, Scotland and Wales. Each endpoint's docs page states its source and coverage.

## Licence

The example code in this repository is released under the MIT licence. Use of the API is covered by the terms at https://propertyinsights.co.uk.
