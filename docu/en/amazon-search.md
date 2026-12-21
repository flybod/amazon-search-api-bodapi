# Search Amazon products by keyword with the Bodapi Amazon Search API

The Bodapi Amazon Search API gives applications a REST endpoint for searching Amazon product listings by query. E-commerce teams can connect it to product discovery or category research, then build filtering and record-keeping around the response they actually receive.

The docs label the endpoint `GET /api/v1/amazon/search` and provide a Gateway request example. Authentication uses the `X-Bodapi-Key` header. The documented query parameters are `query`, `domain`, `device`, `sort_by`, `pages`, `start_page`, and `light_request`.

## Where it fits

- Start product discovery or product research from a search term.
- Build a search request for a chosen Amazon domain and device parameter.
- Feed the response into your own analysis, archive, or monitoring workflow.

These are integration patterns, not a promise that the endpoint returns specific price, review, product-link, or rank fields. The public docs do not show a response schema. Sign in to the Bodapi Playground and run a request to inspect the actual fields.

## Request example

```bash
export BODAPI_API_KEY="your_api_key"
curl -G 'https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search' \\
  -H "X-Bodapi-Key: ${BODAPI_API_KEY}" \\
  --data-urlencode 'pages=1' \\
  --data-urlencode 'query=Pride and prejudice' \\
  --data-urlencode 'device=desktop' \\
  --data-urlencode 'domain=com' \\
  --data-urlencode 'sort_by=bestsellers' \\
  --data-urlencode 'start_page=1' \\
  --data-urlencode 'light_request=true'
```

`Pride and prejudice`, `desktop`, `com`, `bestsellers`, and `true` come from the official request or parameter examples. The docs mark all query parameters optional and the API-key header required.

## Use a real response sample

After running the request, paste the payload into `response_body` in [`examples/response-capture.template.json`](../../examples/response-capture.template.json), or use [`fetch_sample.py`](../../examples/fetch_sample.py) to save a response locally. The script does not upload the payload to GitHub.

The public docs only state that `200 OK` means the request succeeded and returned the endpoint payload. They do not list payload fields. This repository therefore does not include invented business fields or a simulated response sample.

## Credits and getting started

The endpoint page lists a cost of 1 credit per call. On 2026-12-21, the official Amazon plans page showed a 31-day free trial with 100 credits, PRO at `$99/month` with 20,000 credits, and ULTRA at `$199/month` with 50,000 credits. Plans and quotas can change; see the [official plans page](https://bodapi.com/apis/amazon/plans).

[Read the Amazon Search API docs](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search) · [View the Amazon API product page](https://bodapi.com/apis/amazon) · [Contact Bodapi](https://bodapi.com/contact)

## Trademark note

Amazon is a trademark of its respective owner. This page describes an API offered through Bodapi and does not imply Amazon endorsement of Bodapi or this project.
