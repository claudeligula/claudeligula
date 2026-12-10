from __future__ import annotations

import httpx

from claudeligula.types import FetchResult

MAX_CHARS = 80_000
HEADERS = {"User-Agent": "claudeligula/0.1 (+https://x.com/claudeligula)"}


def fetch(url: str) -> FetchResult:
    with httpx.Client(timeout=30, follow_redirects=True, headers=HEADERS) as client:
        r = client.get(url)
    text = r.text
    truncated = len(text) > MAX_CHARS
    return FetchResult(
        url=str(r.url),
        status=r.status_code,
        text=text[:MAX_CHARS],
        truncated=truncated,
    )
