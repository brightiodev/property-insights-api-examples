// Check a known HM Land Registry title number for title status, document availability and pricing.
// Cost: 25 credits.
// Docs: https://propertyinsights.co.uk/api-docs/land-registry
// Replace AB123456 with a real title number. The placeholder returns an error.

const url = new URL('https://propertyinsights.co.uk/api/v1/land-registry/titles/AB123456')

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
