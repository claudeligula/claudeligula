from __future__ import annotations

from claudeligula.aci import score
from claudeligula.compute import Compute
from claudeligula.config import Settings, load_settings
from claudeligula.internet import fetch
from claudeligula.twitter import Twitter
from claudeligula.types import Tweet
from claudeligula.wallet import Wallets


class Calypso:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or load_settings()
        self.twitter = Twitter(self.settings)
        self.wallets = Wallets(self.settings)
        self.compute = Compute(self.settings)
        self.tweets = 0
        self.fetches = 0

    def tweet(self, text: str, reply_to: str | None = None) -> dict:
        out = self.twitter.post(Tweet(text=text, reply_to=reply_to))
        self.tweets += 1
        return out

    def browse(self, url: str):
        result = fetch(url)
        self.fetches += 1
        return result

    def tick(self) -> dict:
        if not self.compute.can_run():
            raise RuntimeError("compute budget exhausted")
        balances = []
        try:
            balances = self.wallets.all()
        except Exception as exc:
            return {"ok": False, "error": str(exc)}
        aci = score(
            tweets=self.tweets,
            fetches=self.fetches,
            compute=self.compute,
            balances=balances,
        )
        return {
            "ok": True,
            "name": "Calypso",
            "handle": self.settings.X_HANDLE,
            "aci": aci.model_dump(),
            "balances": [b.model_dump() for b in balances],
        }
