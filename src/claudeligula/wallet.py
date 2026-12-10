from __future__ import annotations

import httpx

from claudeligula.config import Settings
from claudeligula.types import Balance


class Wallets:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def solana(self) -> Balance:
        addr = self.settings.CALYPSO_SOLANA_ADDRESS
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getBalance",
            "params": [addr],
        }
        with httpx.Client(timeout=30) as client:
            r = client.post(self.settings.SOLANA_RPC_URL, json=payload)
            r.raise_for_status()
            lamports = r.json()["result"]["value"]
        return Balance(chain="solana", address=addr, amount=str(lamports / 1e9), symbol="SOL")

    def bitcoin(self) -> Balance:
        addr = self.settings.CALYPSO_BTC_ADDRESS
        url = f"https://blockstream.info/api/address/{addr}"
        with httpx.Client(timeout=30) as client:
            r = client.get(url)
            r.raise_for_status()
            data = r.json()
        funded = data.get("chain_stats", {}).get("funded_txo_sum", 0)
        spent = data.get("chain_stats", {}).get("spent_txo_sum", 0)
        sats = funded - spent
        return Balance(chain="bitcoin", address=addr, amount=str(sats / 1e8), symbol="BTC")

    def evm(self) -> Balance:
        addr = self.settings.CALYPSO_EVM_ADDRESS
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "eth_getBalance",
            "params": [addr, "latest"],
        }
        with httpx.Client(timeout=30) as client:
            r = client.post(self.settings.EVM_RPC_URL, json=payload)
            r.raise_for_status()
            wei = int(r.json()["result"], 16)
        return Balance(chain="evm", address=addr, amount=str(wei / 1e18), symbol="ETH")

    def all(self) -> list[Balance]:
        return [self.solana(), self.bitcoin(), self.evm()]
