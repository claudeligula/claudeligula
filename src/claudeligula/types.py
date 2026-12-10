from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Chain = Literal["solana", "bitcoin", "evm"]


class Tweet(BaseModel):
    text: str = Field(max_length=280)
    reply_to: str | None = None


class FetchResult(BaseModel):
    url: str
    status: int
    text: str
    truncated: bool = False


class Balance(BaseModel):
    chain: Chain
    address: str
    amount: str
    symbol: str


class ComputeSpend(BaseModel):
    usd: float
    tokens: int
    model: str


class AciScore(BaseModel):
    value: float = Field(ge=0, le=1)
    notes: str
