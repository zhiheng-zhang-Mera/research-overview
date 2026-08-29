# Zhiheng Zhang — Research Overview

> Trustworthy software · evidence provenance · temporal validation · reproducible research systems

This repository is a compact guide to selected research and technical work for a short supervisor conversation.

## Selected Research

### 1. Privacy Lens — Evidence-First Android Privacy Review

**Focus:** trustworthy software, Android privacy, policy-as-code, evidence governance

**Problem**
How can an Android research prototype surface privacy-relevant evidence without turning incomplete device observations or formal rules into unsupported legal conclusions?

**What I did**

- Built a React Native/Android prototype around versioned regulation packs, fail-closed policy checks, and advisory `REVIEW_REQUIRED` outcomes.
- Implemented temporal co-occurrence analysis, a bounded local evidence ledger, provenance isolation, and native Android audit bridges.
- Connected the software artifact to a hash-pinned thesis evidence manifest, reproducibility checks, and explicit claim boundaries.

**Method:** validate provenance and context → evaluate pack-owned rules → apply governance gates → retain bounded local evidence → support human review.

**Evidence / result:** the frozen thesis manifest records a 495-app open-source static corpus and bounded device workflows across 233 packages (203 completed, 30 failed), plus 9 formal safety properties with 9/9 curated mutants detected. These are artifact and bounded-device results—not legal accuracy, commercial-app prevalence, or cross-device validation.

**Links**

- [Original repository at the audited commit](https://github.com/zhiheng-zhang-Mera/GDPR-project/tree/225b03476dd863ee79caf56d96f84d52a379daa5)
- [Technical summary](projects/01-primary-research.md)
- [Final thesis PDF](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/output/pdf/Privacy-Lens-Thesis-Revision-27.pdf)
- [Machine-readable evidence manifest](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/docs/research/thesis-evidence-manifest.json)

### 2. Quant-Ultra — Governed Financial ML Research Infrastructure

**Focus:** point-in-time data, leakage-resistant evaluation, experiment governance, statistical validation

**Problem**
How can a multi-stage financial ML research system make timing, provenance, uncertainty, and failed experiments inspectable instead of treating a successful backtest as decision-grade evidence?

**What I did**

- Developed an 11-phase analysis pipeline with typed stage contracts, point-in-time data lineage, embargoed walk-forward evaluation, and explicit execution assumptions.
- Added statistical gates combining Sharpe-based uncertainty, multiple-testing correction, PBO, block-bootstrap intervals, parameter stability, and out-of-sample checks.
- Built hash-chained experiment records and comparable-benchmark contracts that preserve `ACCEPT`, `HOLD`, and `REJECT` outcomes.

**Method:** freeze data and timing contracts → run fold-local evaluation → model costs and constraints → apply statistical and evidence gates → emit advisory outcomes with provenance.

**Evidence / result:** the governed benchmark capability is implemented and test-covered, but the published benchmark report remains `HOLD` because its new real-data run is `NOT_RUN`. A legacy alternative-signal experiment is retained as `REJECT`, with `alternative_signal_weight=0`.

**Links**

- [Original repository at the audited commit](https://github.com/zhiheng-zhang-Mera/Quant-ultra/tree/f5696e661c2546b3952365f1a113b3bb9b1d5cfb)
- [Technical summary](projects/02-secondary-project.md)
- [Research-method documentation](https://github.com/zhiheng-zhang-Mera/Quant-ultra/tree/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research)
- [Governed negative-result report](https://github.com/zhiheng-zhang-Mera/Quant-ultra/blob/f5696e661c2546b3952365f1a113b3bb9b1d5cfb/docs/research/reports/NEGATIVE_RESULTS_REPORT.md)

## Other Work

| Project | Verified public evidence | Why it is secondary here |
|---|---|---|
| [Distributed ESP32 Health Project](https://github.com/zhiheng-zhang-Mera/Distributed-ESP32-Health-Project/tree/786d34afb5885eb2c9712b964c3babe8b8991080) | Multi-node ESP-NOW source, MAX30102/MPU6050 sensing, Kalman smoothing, peer fallback, wrist-host aggregation, and a hardware demo | Embedded-systems breadth; the repository has no implemented test suite or medical-validation evidence |
| [Firmware Anomaly Noise Detector](https://github.com/zhiheng-zhang-Mera/Firmware_Anomoly_Noise_Detect/tree/cc730f3e92a694ebfa8bc0329218f12549b1e8f5) | Python-generated Random Forest, `emlearn` deployment, 1024-point FFT feature extraction, ESP32 source, and device demos | TinyML proof of concept; training data are synthetic and reported accuracy is in-sample, so no generalization claim is made |
| [Machine Learning for Health](https://github.com/zhiheng-zhang-Mera/Machine-Learning-for-Health-Group-Project/tree/1af1de2acf4ecdfed29ae4efdce7646ff7dad5f1) and [Department Management Capstone](https://github.com/zhiheng-zhang-Mera/CapstoneProject499-Department_Manage_System/tree/e85c1ad3a2743e8766516fe03f20a3eb674ad874) | Public notebook/report for the health project; full-stack source and Jest/Supertest tests for the capstone | Group coursework; the published repositories do not isolate my individual contribution, so neither is featured |

## Current PhD Interests

- Evidence-traceable and fail-closed software for high-stakes domains.
- Point-in-time data systems, temporal validity, and leakage-resistant evaluation.
- Reproducible experiment infrastructure, negative-result retention, and claim governance.
- Human review interfaces that expose uncertainty and missing evidence rather than hiding them.

## Contact

[GitHub: zhiheng-zhang-Mera](https://github.com/zhiheng-zhang-Mera)

_Project classification:_ both featured repositories are individual research/software projects with repository history predominantly under Zhiheng Zhang's identity. Tool-assisted commits are separately attributed where present; the pages describe integration and research ownership rather than claiming unaided authorship of every line.

_GitHub verification:_ repository visibility, featured branches, branch-head commits, and cited public files were checked on 2026-08-29. Implementation links are pinned to the audited commits.
