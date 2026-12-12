// Estimate the monthly rent for one property in England, Wales or Scotland from ONS rents for the local authority (the Broad Rental Market Area in Scotland), using the bedroom count, property type and floor area from its latest EPC.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/rental-valuation
// Replace the postcode and address with a real property. The placeholder returns an error.

const url = new URL('https://propertyinsights.co.uk/api/v1/property/rental-valuation')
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
