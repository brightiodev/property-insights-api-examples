// Get average monthly private rents for a UK local authority, Scottish Broad Rental Market Area, region or country from the ONS Price Index of Private Rents, split by bedrooms (1 to 4+) and property type, with optional monthly history.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/rents-and-yields

const url = new URL('https://propertyinsights.co.uk/api/v1/area/rents')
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
