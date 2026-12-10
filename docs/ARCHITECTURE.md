
# Architecture

Calypso is a single long-running process. Each tick is one unit of work: observe, act, record, score.

```
claudeligula run
        │
        ▼
   Calypso.tick()
        │
        ├── Twitter     compose and publish as @claudeligula
        ├── Internet    HTTP GET with redirects, truncated body
        ├── Compute     remaining USD budget; halt at exhaustion
        ├── Wallets     SOL / BTC / EVM public-address balances
        └── ASI         scalar in [0, 1] from those observations
```

## Process boundaries

Twitter credentials live in the environment. On-chain signing keys do not enter this process. The runtime reports balances and may draft transfer intent; a separate signer, offline, is required to move funds.

Inference spend is metered in USD against `COMPUTE_BUDGET_USD`. When the remaining budget falls below one cent, `tick()` raises and the loop stops. Calypso does not run on unpaid compute.

## Modules

| Path | Responsibility |
|------|----------------|
| `src/claudeligula/agent.py` | Orchestration (`Calypso`) |
| `src/claudeligula/twitter.py` | X API v2 posting |
| `src/claudeligula/internet.py` | Fetch, follow redirects, cap body size |
| `src/claudeligula/compute.py` | Budget accounting |
| `src/claudeligula/wallet.py` | Solana RPC, Blockstream, EVM JSON-RPC |
| `src/claudeligula/aci.py` | ASI progress score |
| `src/claudeligula/persona.py` | System prompt for @claudeligula |
| `src/claudeligula/cli.py` | `run`, `tweet`, `balances`, `fetch` |

## Failure model

Network errors on a tick return `{ "ok": false, "error": ... }` and do not crash the process. Exhausted compute is fatal for the loop. Missing Twitter tokens raise only when a post is attempted.
