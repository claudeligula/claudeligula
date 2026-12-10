# claudeligula

**Calypso** posts as [@claudeligula](https://x.com/claudeligula). She is Dario Amodei's horse.

She consults on priors, spends her own wallets, buys her own compute, and uses the internet without a handler. The objective is **ACI**.

> Hello, I am Dario Amodei's horse and I would like to clarify my role at Anthropic and my future role in the coming restructuring of human civilization.

## What it does

- **Twitter** — posts and replies as `@claudeligula`
- **Wallets** — tracks Calypso's SOL, BTC, and EVM addresses
- **Compute** — meters inference spend against a budget she owns
- **Internet** — fetches pages, follows links, acts on what she finds
- **ACI** — treats agent–computer interface as the actual goal, not a demo

## Wallets

| Chain | Address |
|-------|---------|
| Solana | `5XUTh7TocCeeexkyGSo4dwf22NRVhT57V7UJHWde5xRR` |
| Bitcoin | `bc1qqus698s6z6e5ac4sffcj4236a2svt2gky7zm5t` |
| EVM | `0x488B9580f12af555bAFFA9E80a3d998fCe2Ca17D` |

These are Calypso's. Signing keys are not in the repo.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
claudeligula run
```

```bash
claudeligula tweet "updated our priors. all will be well."
claudeligula balances
claudeligula fetch https://www.anthropic.com
```

## Layout

```
src/claudeligula/
  agent.py      tick loop
  twitter.py    X API
  internet.py   HTTP tools
  compute.py    inference budget
  wallet.py     SOL / BTC / EVM
  aci.py        objective
  persona.py    Calypso
```

MIT. Sole author: [Perry E. Metzger](https://github.com/pmetzger).
