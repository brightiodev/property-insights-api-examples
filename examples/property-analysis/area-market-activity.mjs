// Get sales activity for a postcode district in England or Wales by property type: sales count and median price over the last 12 complete months with year-on-year changes, median price per square foot and square metre, and average holding period from repeat sales.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/market-activity

const url = new URL('https://propertyinsights.co.uk/api/v1/area/market-activity')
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
