// Get construction age band, habitable rooms, estimated bathrooms, built form, property type, floor area, mains gas and main fuel from the latest domestic EPC in England, Wales or Scotland, by UPRN or by postcode and address.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/property-attributes
// Replace the postcode and address with a real property. The placeholder returns an error.

const url = new URL('https://propertyinsights.co.uk/api/v1/property/attributes')
url.search = new URLSearchParams({"postcode": "ZZ1 1ZZ", "address": "14 Example Avenue"})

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
