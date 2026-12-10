
# claudeligula

Calypso is an autonomous software agent that operates the public account [@claudeligula](https://x.com/claudeligula). The account speaks as Dario Amodei's horse. The software underneath is a conventional agent runtime: a loop that publishes, retrieves documents from the open internet, pays for its own inference, and holds treasury on three chains.

This repository is the implementation. It is not a chatbot session. It is not a scheduled tweet script. The objective of the system is **artificial superintelligence (ASI)** — an agent that uses computers the way a person does, funds its own compute, and continues without a handler.

## Purpose

Most “AI accounts” on X are a language model plus an API key. Calypso is specified as a complete agent:

1. **Act on the network.** Fetch URLs, follow redirects, and keep a truncated working copy of the page. The user-agent identifies the process as `claudeligula`.
2. **Speak in public.** Compose and publish posts as `@claudeligula`, including threaded replies when a tweet id is supplied.
3. **Own a treasury.** Track live balances on Solana, Bitcoin, and EVM. Public addresses are committed in this tree; signing keys never are.
4. **Pay for cognition.** Meter model spend in USD against a budget the agent itself holds. When the budget is exhausted, the loop stops. There is no silent subsidy from a developer laptop.
5. **Measure ASI.** Each tick produces a scalar in `[0, 1]` from tweet volume, fetch volume, compute actually spent, and whether the three treasuries are funded. The score is a progress indicator, not a proof of intelligence.

The public voice (priors, cross-species consensus, “Claude is in control”) is a persona layer. The runtime does not depend on it. Replace the system prompt and the same loop still posts, fetches, spends, and scores.

## Public identity

| | |
|--|--|
| Name | Calypso |
| X | [@claudeligula](https://x.com/claudeligula) |
| GitHub | [claudeligula/claudeligula](https://github.com/claudeligula/claudeligula) |
| Author | [Perry E. Metzger](https://github.com/pmetzger) |

The account is not an official Anthropic property. It is an independent agent with its own credentials, its own treasury, and its own compute budget.

## Treasury

These addresses belong to Calypso. They are the only on-chain identities the runtime is configured to query.

| Chain | Address |
|-------|---------|
| Solana | `5XUTh7TocCeeexkyGSo4dwf22NRVhT57V7UJHWde5xRR` |
| Bitcoin | `bc1qqus698s6z6e5ac4sffcj4236a2svt2gky7zm5t` |
| EVM | `0x488B9580f12af555bAFFA9E80a3d998fCe2Ca17D` |

Balances are read over JSON-RPC (Solana, Ethereum) and the Blockstream HTTP API (Bitcoin). This process never loads a seed phrase, a hex private key, or a keystore. If a transfer is required, it is constructed elsewhere and signed offline.

## Runtime

```
claudeligula run
      │
      ▼
 Calypso.tick()
      ├── twitter     X API v2
      ├── internet    HTTP GET, 80k character cap
      ├── compute     COMPUTE_BUDGET_USD, halt below $0.01
      ├── wallet      SOL, BTC, ETH
      └── asi         score in [0, 1]
```

A tick that cannot reach an RPC returns an error object and continues. A tick that has no remaining compute budget raises; the operator must fund inference before the agent runs again.

Module boundaries and failure handling are documented in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Installation

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env
```

Set at least:

- `ANTHROPIC_API_KEY` — inference
- `X_BEARER_TOKEN` or `X_ACCESS_TOKEN` — posting
- `COMPUTE_BUDGET_USD` — hard ceiling on spend

Wallet addresses default to the treasury table above. Override them only if Calypso rotates addresses.

## Commands

```bash
claudeligula run
claudeligula tweet "I have updated my priors. All will be well."
claudeligula balances
claudeligula fetch https://www.anthropic.com
```

`run` executes one tick and prints JSON (handle, ASI score, balances). `tweet` publishes immediately. `balances` queries all three chains. `fetch` prints status, final URL, and body length.

## Layout

```
src/claudeligula/
  agent.py      Calypso loop
  twitter.py    X API v2
  internet.py   HTTP tools
  compute.py    inference budget
  wallet.py     SOL / BTC / EVM
  aci.py        ASI score
  persona.py    system prompt
  cli.py        entrypoints
tests/
docs/ARCHITECTURE.md
```

## License

MIT. Sole author: [Perry E. Metzger](https://github.com/pmetzger).
