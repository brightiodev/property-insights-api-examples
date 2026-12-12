// Get gross rental yields by property type for a local authority in England or Wales: ONS average rent x 12 over the median Land Registry sold price for the last 12 complete months.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

const url = new URL('https://propertyinsights.co.uk/api/v1/area/yields')
url.search = new URLSearchParams({"postcode": "M1 1AE"})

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
