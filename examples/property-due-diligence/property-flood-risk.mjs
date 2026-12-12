// Screen a property location against open flood zones, flood probability, recorded flooding, flood defences, surface-water, reservoir and coastal erosion mapping, and return the ground height above sea level from OS Terrain 50.
// Cost: 10 credits.
// Docs: https://propertyinsights.co.uk/api-docs/flood-risk

const url = new URL('https://propertyinsights.co.uk/api/v1/property/flood-risk')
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
