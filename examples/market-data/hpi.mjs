// Query UK House Price Index series by region with optional segmentation and metrics filters.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/house-price-index

const url = new URL('https://propertyinsights.co.uk/api/v1/hpi')
url.search = new URLSearchParams({"region": "london"})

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
