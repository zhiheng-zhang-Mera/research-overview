# Quant-Ultra — Governed Financial ML Research Infrastructure

> **30-second summary:** Quant-Ultra is my auditable financial ML research infrastructure. It makes point-in-time data, fold-local evaluation, execution assumptions, statistical gates, and experiment lineage explicit while keeping negative and missing evidence visible.

[← Back to research overview](../README.md)

## Research Question / Problem

How can a multi-stage quantitative research pipeline prevent timing leakage, preserve experiment lineage, compare candidates under one contract, and avoid promoting a favorable backtest into an unsupported investment conclusion?

## Why It Matters

Financial ML combines non-stationary data, repeated model selection, execution frictions, and strong incentives to report favorable intervals. Without explicit timing, provenance, benchmark, and statistical contracts, a result can look precise while remaining irreproducible or economically misleading.

## My Contribution

- Developed an 11-phase analysis-only pipeline from data and models through simulated execution, audit, governance, and advisory output.
- Implemented SHA-256 data lineage and an embargoed walk-forward test with fold-local parameter selection.
- Added PSR, Holm correction, PBO, block-bootstrap, stability, and OOS gates.
- Built a hash-chained experiment registry and same-contract benchmark enforcement.
- Preserved a rejected alternative signal as disabled evidence.

History is mostly under my identity, with a smaller set of Codex commits. I claim research framing, integration, validation, and evidence-boundary ownership—not unaided authorship of every line.

## Method / Architecture

```mermaid
flowchart LR
    A[Point-in-time inputs] --> B[Hashed data manifest]
    B --> C[Fold-local features and models]
    C --> D[Embargoed walk-forward test]
    D --> E[Costs, liquidity, and constraints]
    E --> F[Statistical and evidence gates]
    F --> G[PASS / HOLD / REJECT record]
    G --> H[Advisory output only]
```

Signals are tied to `as_of`; close-derived signals execute no earlier than the next eligible open. Data and parameter versions, fold-local selection, costs, long-only constraints, and separate evidence gates are explicit.

## Evidence / Current Results

Current evidence supports governance behavior, not performance:

- comparable benchmarks enforce shared dates, data version, capital, costs, and constraints;
- the report remains `HOLD` because no new same-contract real-data benchmark ran (`Data version: NOT_RUN`);
- the statistical gate returns `HOLD` for insufficient or unstable evidence rather than promoting a candidate on return or Sharpe alone;
- a legacy real-news signal remains `REJECT`, with `alternative_signal_weight=0`;
- the system is analysis-only and does not submit broker orders.

This supports an infrastructure claim—not superior returns, investment validity, or future performance.

## Technical Stack

| Area | Technology | Evidence |
|---|---|---|
| Research pipeline | Python 3.11/3.12-compatible code, pandas, NumPy, SciPy | [`requirements.txt`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/requirements.txt) |
| ML and optimization | scikit-learn, LightGBM, statsmodels, CVXPY, Optuna | [`requirements.txt`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/requirements.txt) |
| Data governance | SHA-256 manifests, point-in-time data bus, schema contracts | [`data_provenance.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/data_provenance.py) |
| Evaluation | Embargoed walk-forward tests, execution and trading-cost models | [`walk_forward_backtest.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/walk_forward_backtest.py) |
| Quality gates | pytest, Ruff, mypy configuration, GitHub Actions | [`pyproject.toml`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/pyproject.toml) |

## Technical Deep-Dive Anchors

- Pipeline entry and stage orchestration: [`Quant-4/Main/main.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/main.py)
- Point-in-time data and result lineage: [`Quant-4/Main/data_provenance.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/data_provenance.py)
- Leakage-resistant walk-forward evaluation: [`Quant-4/Main/walk_forward_backtest.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/walk_forward_backtest.py)
- Statistical validation: [`Quant-4/Main/statistical_validation_v2.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/statistical_validation_v2.py)
- Append-only experiment registry: [`Quant-4/Main/experiment_registry.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/experiment_registry.py)
- Same-contract benchmark enforcement: [`Quant-4/Main/benchmark_governance.py`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/Main/benchmark_governance.py)
- Focused research tests: [`Quant-4/tests/`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/tree/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/Quant-4/tests)
- Method and claim boundaries: [`docs/research/`](https://github.com/zhiheng-zhang-Mera/Quant-ultra/tree/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research)

## Limitations

- The current benchmark report demonstrates a governed capability, not a new real-market comparative result.
- Backtests remain sensitive to data revisions, historical universe construction, fees, liquidity, and unmodelled market impact.
- The external ETF experiment uses a static liquid universe and is not a historical-constituent study.
- Statistical corrections do not remove survivorship bias, vendor revisions, regime change, or execution-model misspecification.
- Local result manifests cannot be independently reproduced without access to identical input bytes.
- No live broker connectivity or personalized investment advice is provided.

## What I Would Extend Next

- Execute a preregistered same-contract benchmark on an immutable data snapshot and retain all candidate outcomes.
- Add historical-constituent and vendor-revision tests to separate data-quality sensitivity from model sensitivity.
- Evaluate transfer across markets and regimes with target-market search fixed at zero after source-market freezing.
- Make every result resolve to code, data hashes, parameters, and an experiment record.

## Links

- [Original repository](https://github.com/zhiheng-zhang-Mera/Quant-ultra/tree/f5696e661c2546b3952365f1a113b3bb9b1d5cfb)
- [Research methodology](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research/METHODOLOGY.md)
- [Comparable benchmark report](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research/reports/BENCHMARK_REPORT.md)
- [Negative-result report](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research/reports/NEGATIVE_RESULTS_REPORT.md)
