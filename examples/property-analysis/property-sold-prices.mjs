// Get sold prices history with filtering by postcode, type, bedrooms, and price range.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/sold-prices

const url = new URL('https://propertyinsights.co.uk/api/v1/property/sold-prices')
url.search = new URLSearchParams({"postcode": "EC2Y 8BN", "limit": 5})

const response = await fetch(url, {
  headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY },
})
const body = await response.json()

if (!response.ok) {
  console.error(`${response.status}: ${body?.data?.error?.message || response.statusText}`)
  process.exit(1)
}
console.log('Credits charged:', response.headers.get('x-credits-charged'))
console.log(JSON.stringify(body.data ?? body, null, 2))
