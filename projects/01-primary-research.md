# Privacy Lens — Evidence-First Android Privacy Review

> **30-second summary:** Privacy Lens is my Android privacy research prototype and thesis artifact. It uses versioned regulation packs, bounded temporal evidence, fail-closed validation, and reproducible manifests without promoting incomplete observations into a legal verdict.

[← Back to research overview](../README.md)

## Research Question / Problem

How can a privacy-review application combine limited Android observations with regulation-derived rules while keeping provenance, uncertainty, and legal claim boundaries explicit?

## Why It Matters

Android evidence is incomplete and platform-restricted, while legal interpretation requires context that software cannot infer safely. A useful research system must therefore expose what it observed, what rule was applied, what evidence is missing, and why the result still requires human review.

## My Contribution

- Connected the prototype, policy layer, tests, device evidence, and thesis artifact in an individual research/software repository.
- Implemented pack-owned advisory rules and temporal evaluation with order invariance, deduplication, bounded windows, evidence hashing, and guarded state restoration.
- Integrated React Native screens with Kotlin/WorkManager audit components and a clearly synthetic debug-only acceptance path.
- Added manifests and verification scripts that derive thesis counts from pinned receipts.

Repository history is predominantly under my identity; I claim research and integration ownership, not unaided authorship of every line.

## Method / Architecture

```mermaid
flowchart LR
    A[Observed Android summary] --> C[Provenance and context validation]
    B[Clearly labelled synthetic fixture] --> C
    C --> D[Versioned regulation pack]
    D --> E[Temporal and formal evaluation]
    E --> F[Fail-closed governance gates]
    F --> G[Bounded local evidence ledger]
    G --> H[Advisory human review]
```

The engine compiles the active pack's mapping, validates provenance, merges only in-window de-duplicated observations, and emits hashed evidence. The UI cannot create a reassuring legal state by itself.

## Evidence / Current Results

Release `1.15.0` records:

- a hash-pinned open-source static census of 495 F-Droid apps;
- bounded device workflows over 233 distinct packages: 203 completed and 30 failed;
- 98 packages with valid PSS telemetry;
- one FlowDroid receipt and zero XML artifacts, preserved as missing evidence;
- nine named formal safety properties and nine curated mutation cases, with all nine mutants detected;
- independent mapping review status `NOT_RUN`, with reviewer counts and agreement metrics left `null`.

These are purposively selected open-source and bounded-execution results—not population prevalence, commercial-app evidence, legal ground truth, or cross-device reliability.

## Technical Stack

| Area | Technology | Evidence |
|---|---|---|
| Mobile application | React Native 0.81.5, Expo 54, TypeScript | [`package.json`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/package.json) |
| Native Android bridge | Kotlin, WorkManager, Expo module bridge | [`PrivacyInspectorModule.kt`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/android/app/src/main/java/com/zhihengzhang/privacylens/privacy/PrivacyInspectorModule.kt) |
| Policy and evidence logic | TypeScript regulation packs, formal constraints, SHA-256 evidence | [`src/regulations/`](https://github.com/zhiheng-zhang-Mera/GDPR-project/tree/225b03476dd863ee79caf56d96f84d52a379daa5/src/regulations) |
| Verification | Node scripts, deterministic TypeScript/JavaScript suites | [`ARTIFACT.md`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/ARTIFACT.md) |
| Thesis artifact | LaTeX source, generated result macros, rendered PDF | [`Thesis/Final/`](https://github.com/zhiheng-zhang-Mera/GDPR-project/tree/225b03476dd863ee79caf56d96f84d52a379daa5/Thesis/Final) |

## Technical Deep-Dive Anchors

- Main rule-pack evaluator: [`src/compliance/RulePackComplianceEngine.ts`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/src/compliance/RulePackComplianceEngine.ts)
- Temporal evidence and hashing: [`src/compliance/TemporalCooccurrenceEngine.ts`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/src/compliance/TemporalCooccurrenceEngine.ts)
- Pack-owned GDPR rules: [`src/regulations/packs/euGdpr.ts`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/src/regulations/packs/euGdpr.ts)
- Loadable formal policy boundary: [`src/regulations/formalPolicy.ts`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/src/regulations/formalPolicy.ts)
- Application orchestration and persistence: [`src/context/PrivacyContext.tsx`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/src/context/PrivacyContext.tsx)
- Governance/property tests: [`tests/runGovernanceAndPropertyTests.ts`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/tests/runGovernanceAndPropertyTests.ts)
- Thesis evidence authority: [`docs/research/thesis-evidence-manifest.json`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/docs/research/thesis-evidence-manifest.json)
- Reproduction entry point: [`ARTIFACT.md`](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/ARTIFACT.md)

## Limitations

- Ordinary Android applications cannot inspect unrestricted AppOps history for other apps; a blank audit is not evidence that no access occurred.
- The controlled device path is synthetic debug evidence, not observation of another app or proof of a privacy event.
- The recorded physical evidence is bounded to one OPPO PERM00 handset and does not establish multi-OEM reliability.
- The formal mapping has not received the recorded independent legal review; the manifest correctly retains `NOT_RUN` and `null` values.
- The repository has no supplied top-level redistribution licence, so the portfolio links to it instead of copying its source or artifacts.

## What I Would Extend Next

- Run preregistered independent mapping review and retain disagreements.
- Evaluate comprehension and decision quality with participants, separating interface usefulness from legal correctness.
- Repeat the bounded device protocol across OEMs and Android versions with identical evidence contracts.
- Execute the authorised commercial-app study only when the corpus, credentials, device authority, and cleanup conditions are genuinely available.

## Links

- [Original repository](https://github.com/zhiheng-zhang-Mera/GDPR-project/tree/225b03476dd863ee79caf56d96f84d52a379daa5)
- [Final thesis source](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/Thesis/Final/main.tex)
- [Rendered thesis PDF](https://github.com/zhiheng-zhang-Mera/GDPR-project/blob/225b03476dd863ee79caf56d96f84d52a379daa5/output/pdf/Privacy-Lens-Thesis-Revision-27.pdf)
- [Testing reports](https://github.com/zhiheng-zhang-Mera/GDPR-project/tree/225b03476dd863ee79caf56d96f84d52a379daa5/testing-report)
