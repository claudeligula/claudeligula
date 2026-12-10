# Calypso architecture

Calypso (`@claudeligula`) is a single long-running process.

```
loop
  ├─ twitter   post / reply as @claudeligula
  ├─ internet  fetch URLs, search, follow links
  ├─ compute   spend budget on model calls
  ├─ wallet    inspect SOL / BTC / EVM balances
  └─ aci       score progress toward ACI
```

No human in the loop after start. Keys for Twitter live in the environment.
On-chain keys never enter this process — only public addresses are configured.
The agent reports balances and drafts transfers; signing is a separate step.

ACI here means *agent–computer interface*: the horse acts on the internet
with the same tools a person would use, and pays for its own inference.
