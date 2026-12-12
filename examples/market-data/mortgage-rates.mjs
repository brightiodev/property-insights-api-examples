// Get historical UK mortgage rates with optional term, LTV, and date filtering.
// Cost: 1 credit.
// Docs: https://propertyinsights.co.uk/api-docs/mortgage-rates

const url = new URL('https://propertyinsights.co.uk/api/v1/mortgage-rates')
url.search = new URLSearchParams({"term": "2year", "ltv": "75", "limit": 6})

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
