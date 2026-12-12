// Find Great Britain address suggestions from a partial address or full postcode.
// Cost: 0 credits.
// Docs: https://propertyinsights.co.uk/api-docs/address-autocomplete

const url = new URL('https://propertyinsights.co.uk/api/v1/address/autocomplete')
url.search = new URLSearchParams({"query": "EC2R 8AH", "limit": 5})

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
