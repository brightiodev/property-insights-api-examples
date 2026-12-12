// Get combined census age, household, tenure, bedrooms, ethnicity, religion, qualifications, and occupation data for a postcode: Census 2021 for England and Wales, Scotland's Census 2022 for Scotland.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/demographics

const url = new URL('https://propertyinsights.co.uk/api/v1/area/demographics')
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
