// Calculate property purchase tax: SDLT for England and Northern Ireland, LTT for Wales, LBTT and ADS for Scotland.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/stamp-duty-land-tax

const url = new URL('https://propertyinsights.co.uk/api/v1/sdlt/calculate')

const response = await fetch(url, {
  method: 'POST',
  headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY, 'Content-Type': 'application/json' },
  body: JSON.stringify({"propertyType": "residential", "propertyPrice": 350000, "firstTimeBuyer": false, "higherRate": false, "ukResident": true}),
})
const body = await response.json()

if (!response.ok) {
  console.error(`${response.status}: ${body?.data?.error?.message || response.statusText}`)
  process.exit(1)
}
console.log('Credits charged:', response.headers.get('x-credits-charged'))
console.log(JSON.stringify(body.data ?? body, null, 2))
