from __future__ import annotations

import httpx

from claudeligula.config import Settings
from claudeligula.persona import compose
from claudeligula.types import Tweet

API = "https://api.x.com/2"


class Twitter:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def _headers(self) -> dict[str, str]:
        token = self.settings.X_BEARER_TOKEN or self.settings.X_ACCESS_TOKEN
        if not token:
            raise RuntimeError("set X_BEARER_TOKEN or X_ACCESS_TOKEN")
        return {"Authorization": f"Bearer {token}"}

    def post(self, tweet: Tweet) -> dict:
        body: dict = {"text": compose(tweet.text)}
        if tweet.reply_to:
            body["reply"] = {"in_reply_to_tweet_id": tweet.reply_to}
        with httpx.Client(timeout=30) as client:
            r = client.post(f"{API}/tweets", headers=self._headers(), json=body)
            r.raise_for_status()
            return r.json()
