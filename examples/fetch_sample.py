#!/usr/bin/env python3
"""Make one Bodapi Amazon Search API request and save the actual JSON response locally.

Set BODAPI_API_KEY in the environment first. The response is written locally and
is not uploaded or committed automatically.
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

URL = "https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search"
PARAMS = {
    "pages": "1",
    "query": "Pride and prejudice",
    "device": "desktop",
    "domain": "com",
    "sort_by": "bestsellers",
    "start_page": "1",
    "light_request": "true",
}


def main() -> int:
    api_key = os.environ.get("BODAPI_API_KEY")
    if not api_key:
        print("Set BODAPI_API_KEY in your environment before running this script.", file=sys.stderr)
        return 2

    request_url = f"{URL}?{urlencode(PARAMS)}"
    request = Request(request_url, headers={"X-Bodapi-Key": api_key}, method="GET")
    try:
        with urlopen(request, timeout=60) as response:
            status = response.status
            payload_bytes = response.read()
    except HTTPError as exc:
        payload_bytes = exc.read()
        print(f"HTTP {exc.code}: {payload_bytes.decode('utf-8', errors='replace')}", file=sys.stderr)
        return 1
    except URLError as exc:
        print(f"Request failed: {exc.reason}", file=sys.stderr)
        return 1

    try:
        payload = json.loads(payload_bytes)
    except json.JSONDecodeError:
        print("The response was not valid JSON; raw response was not saved.", file=sys.stderr)
        return 1

    output = Path(__file__).with_name("amazon-search-response.actual.json")
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"HTTP {status}. Actual response saved to {output}")
    print(f"Captured at {datetime.now(timezone.utc).isoformat()}")
    print("Review the payload and provider terms before publishing it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
