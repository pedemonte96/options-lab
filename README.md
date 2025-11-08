# options-lab

From‑scratch **vanilla options** lab: Black–Scholes pricing + Greeks, a robust **implied‑vol solver**, lattice & Monte Carlo pricers, and a small **hedging workbench** (protective puts, collars, delta hedging). Built to learn deeply and to be usable for simple personal hedges.

## What’s here (today)
- Project scaffold with packaging, tests, lint, and CI.
- Code will live under `src/optlab/` (import as `optlab`).

## Roadmap (high level)
1. Black–Scholes pricer + Greeks (analytic, numerically stable).
2. Implied volatility solver (Brent + Newton fallback).
3. Lattices for American features; dividends.
4. Monte Carlo with variance reduction.
5. Hedging workbench (strategies + delta‑hedging P&L).
6. IV surface foundations (smiles, simple no‑arb checks).
7. Packaging/docs/CLI polish.

> Educational project — **not** investment advice.

## Quickstart (dev)
```bash
pip install -e ".[dev]"
pytest -q
