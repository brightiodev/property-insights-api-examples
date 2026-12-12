// Get Police UK crime aggregation for a postcode over a recent month window, with percentiles against homes in England or Wales.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/crime-statistics

const url = new URL('https://propertyinsights.co.uk/api/v1/crime/by-postcode')
url.search = new URLSearchParams({"postcode": "EC2R 8AH", "months": 3})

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
