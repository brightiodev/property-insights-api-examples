// Search nearby schools by postcode in England, Wales and Scotland with phase and type filters.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/schools

const url = new URL('https://propertyinsights.co.uk/api/v1/schools/search')
url.search = new URLSearchParams({"postcode": "EC2Y 8BN", "radius": 1, "limit": 5})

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
