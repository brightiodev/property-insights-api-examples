const BASE_URL = 'https://propertyinsights.co.uk/api/v1'

async function propertyAttributes(postcode, address) {
  const url = new URL(`${BASE_URL}/property/attributes`)
  url.search = new URLSearchParams({ postcode, address })

  const response = await fetch(url, {
    headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY }
  })
  const body = await response.json()

  if (!response.ok) {
    throw new Error(`${response.status}: ${body?.data?.error?.message || response.statusText}`)
  }
  console.log('Credits charged:', response.headers.get('x-credits-charged'))
  return body.data
}

propertyAttributes('ZZ1 1ZZ', '14 Example Avenue')
  .then(data => console.log(data))
  .catch(error => console.error(error.message))
