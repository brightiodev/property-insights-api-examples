// Find known planning, heritage and nature designations near a postcode or coordinate in England, Wales and Scotland, such as listed buildings, conservation areas, scheduled monuments, SSSIs and national parks.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/planning-constraints

const url = new URL('https://propertyinsights.co.uk/api/v1/planning/constraints')
url.search = new URLSearchParams({"postcode": "EC2Y 8BN"})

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
