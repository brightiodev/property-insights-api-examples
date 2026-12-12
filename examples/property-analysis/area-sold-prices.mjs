// Get sold property prices for a postcode area in England or Wales from the complete Land Registry Price Paid dataset.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/area-sold-prices

const url = new URL('https://propertyinsights.co.uk/api/v1/area/sold-prices')
url.search = new URLSearchParams({"area": "EC2Y", "limit": 5})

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
