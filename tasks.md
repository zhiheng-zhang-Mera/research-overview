# tasks.md — One-Shot Research Portfolio Build Task

## Objective

Build a concise, technically credible **research portfolio repository** for a **20-minute PhD supervisor Zoom interview**.

The portfolio is not a thesis-defense deck, not a résumé clone, and not a replacement for the original source repositories.

Its purpose is to let the candidate:

1. open one clean landing page at the beginning of the interview;
2. explain the strongest research work in roughly 1–2 minutes;
3. jump directly into technical evidence when asked;
4. return to the overview without losing context;
5. support a natural supervisor-fit conversation rather than a formal presentation.

---

# 1. Operating Mode

Work autonomously from the repositories, documents, and files currently available in the workspace.

Do not wait for step-by-step instructions.

Inspect the available material, make reasonable project-selection decisions, build the portfolio structure, write the content, validate it, and leave the repository in a presentation-ready state.

Only stop for user input if a genuinely blocking ambiguity cannot be resolved from available evidence.

When evidence is incomplete, prefer conservative wording rather than guessing.

---

# 2. Core Principles

## 2.1 Evidence first

Every public claim must be traceable to something real, such as:

- source code;
- README files;
- configuration files;
- notebooks;
- experiment scripts;
- test suites;
- reports;
- thesis text;
- figures;
- tables;
- datasets;
- commit history;
- generated results.

Never invent:

- metrics;
- dataset sizes;
- accuracy values;
- publication status;
- technologies;
- implementation ownership;
- experimental outcomes;
- supervisor relevance;
- research novelty.

If a claim is only partially supported, weaken the wording.

Example:

Bad:

> I developed a novel Android privacy analysis framework.

Better:

> I implemented an Android analysis pipeline for examining privacy-related behavior across APKs.

---

## 2.2 Do not duplicate source repositories

The portfolio is a navigation and explanation layer.

Do not copy entire source trees into this repository.

Instead:

- link to the original repository;
- reference exact implementation paths;
- point to experiment folders;
- point to figures or outputs;
- point to reports or thesis sections.

Tiny excerpts may be included only when essential for explanation.

---

## 2.3 Optimize for a 20-minute interview

The public landing page should be understandable in **30–60 seconds**.

A featured project should be explainable in **1–2 minutes**.

A technical project page should be readable in **under 3 minutes**.

Do not create long narrative prose.

Prefer:

- short paragraphs;
- compact bullets;
- tables;
- architecture diagrams;
- direct links;
- clear headings.

Avoid:

- résumé repetition;
- decorative content;
- generic AI-style language;
- marketing language;
- unnecessary background exposition.

---

# 3. Repository Structure

Create or normalize the portfolio repository to this structure:

```text
research-overview/
├── README.md
├── tasks.md
├── prompt.md
├── projects/
│   ├── 01-primary-research.md
│   ├── 02-secondary-project.md
│   └── 03-optional-project.md
├── assets/
│   └── ...
├── private/
│   └── interview-cheatsheet.md
├── scripts/
│   └── check_repo.py
└── .gitignore
```

Rules:

- `README.md` is the screen-share landing page.
- `projects/*.md` contain technical summaries.
- `assets/` contains only useful diagrams or figures.
- `private/` contains interview notes and must be ignored by git.
- `tasks.md` and `prompt.md` remain in the repository for reproducibility.
- `scripts/check_repo.py` validates placeholders and basic consistency.

---

# 4. Phase A — Inventory Existing Work

Inspect all available candidate repositories and relevant supporting documents.

For each repository, identify:

1. project name;
2. research or engineering goal;
3. whether it is research, coursework, personal work, group work, thesis work, or tooling;
4. the candidate's likely personal contribution;
5. implementation depth;
6. research relevance;
7. available evidence;
8. project maturity;
9. whether it is easy to explain in an interview;
10. whether it complements the other candidate projects.

Do not judge only from repository names or READMEs.

Inspect the actual implementation path.

Look for:

- entry points;
- major modules;
- data-processing pipelines;
- analysis logic;
- experiments;
- evaluation scripts;
- tests;
- output folders;
- reports;
- diagrams;
- configuration files;
- meaningful commits.

---

# 5. Phase B — Rank and Select Projects

Rank candidate projects using this priority:

1. research relevance;
2. independent contribution;
3. technical depth;
4. evidence quality;
5. clarity of problem definition;
6. suitability for a short interview explanation;
7. complementarity with the other selected projects;
8. likely relevance to a CS PhD supervisor.

Select **at most 3 featured projects**.

Preferred composition:

### Project 1 — Primary research project

Usually the Master's thesis or strongest research project.

It should demonstrate:

- research question formulation;
- methodology;
- implementation;
- empirical evaluation;
- limitations;
- future work.

### Project 2 — Complementary technical project

Choose something that demonstrates technical depth not already obvious from Project 1.

Examples:

- systems;
- security;
- ML;
- data engineering;
- software analysis;
- tooling;
- infrastructure;
- reverse engineering.

### Project 3 — Optional breadth project

Use only if it adds meaningful breadth.

Do not include a third project just to fill space.

Two strong projects are better than three repetitive projects.

---

# 6. Phase C — Build README.md

The README is the main interview page.

Use this structure:

```markdown
# Zhiheng Zhang — Research Overview

> 3–5 concise research/technical keywords

One short sentence explaining that this repository is a compact overview of selected research and technical work.

## Selected Research

### 1. Project Name

**Focus:** ...

**Problem**
One sentence.

**What I did**
- ...
- ...
- ...

**Method**
One concise line or 2–3 bullets.

**Evidence / result**
One concrete result, milestone, dataset, system capability, validated output, or clearly labeled preliminary finding.

**Links**
- Original repository
- Technical summary
- Report / thesis / artifact if available

### 2. ...

### 3. ...

## Other Work

Small table with only useful secondary projects.

## Current PhD Interests

3–5 specific research-interest bullets.

## Contact

Minimal contact information if already available.
```

README constraints:

- no wall of text;
- avoid repeating educational history unless needed;
- no long biography;
- no unsupported adjectives;
- strongest project first;
- keep scrolling minimal;
- make links obvious;
- ensure the page still works if the supervisor interrupts after 30 seconds.

---

# 7. Phase D — Build Project Technical Pages

For each selected project, create a project page using this structure:

```markdown
# Project Name

> **30-second summary:** one concise spoken-style summary.

## Research Question / Problem

What specific problem is being addressed?

## Why It Matters

2–3 sentences maximum.

## My Contribution

- ...
- ...
- ...

Clearly distinguish individual work from group work.

## Method / Architecture

Explain the main pipeline or architecture.

Prefer a compact diagram when useful.

## Evidence / Current Results

Use concrete evidence.

Examples:

- evaluated on X artifacts;
- implemented pipeline stages A/B/C;
- produced reproducible output;
- generated dataset;
- validated against tests;
- completed a thesis milestone;
- obtained preliminary results.

Never fabricate numbers.

## Technical Stack

| Area | Technology | Evidence |
|---|---|---|
| ... | ... | exact repo path |

## Technical Deep-Dive Anchors

Provide exact paths or links for quick interview navigation.

Examples:

- Main pipeline: `src/...`
- Analysis core: `...`
- Experiment runner: `...`
- Evaluation: `...`
- Results: `...`
- Tests: `...`

## Limitations

- ...
- ...

## What I Would Extend Next

- ...
- ...

## Links

- Original repository
- Report
- Thesis
- Dataset
- Demo
```

---

# 8. Phase E — Architecture / Visuals

Add a visual only if it materially helps explain a project.

Preferred visuals:

- system pipeline;
- analysis workflow;
- data flow;
- experiment architecture;
- module relationship diagram.

Do not add decorative graphics.

Use Mermaid where appropriate.

Example:

```mermaid
flowchart LR
    A[Input APKs] --> B[Preprocessing]
    B --> C[Analysis]
    C --> D[Aggregation]
    D --> E[Evaluation]
```

Only use a diagram if it accurately reflects the real project.

---

# 9. Phase F — Build private/interview-cheatsheet.md

This file is for the candidate only and must be ignored by git.

Create:

```markdown
# 20-Minute Interview Cheat Sheet

## 60-second introduction

A natural spoken introduction.

## Primary project — 90-second answer

Problem:
...

What I did:
...

Method:
...

Result:
...

Why it matters:
...

## Secondary project — 60-second answer

...

## Likely technical questions

### What exactly did you implement yourself?
...

### Why did you choose this method?
...

### What was technically hardest?
...

### What are the limitations?
...

### What would you do next?
...

### How would you improve the evaluation?
...

### What would you change if you restarted the project?
...

## Research-fit questions

### What research direction do you want for the PhD?
...

### How does your previous work connect to this lab?
...

## Questions for the supervisor

1. What kind of project do you currently have in mind for a new PhD student?
2. Based on my background, which part do you think fits your group particularly well?
3. Optional third question if time remains.
```

Write the answers in natural spoken English.

Do not make them sound memorized or scripted.

---

# 10. Phase G — Add .gitignore

Ensure at least:

```gitignore
private/

__pycache__/
*.pyc

.DS_Store
Thumbs.db
.vscode/
.idea/
```

---

# 11. Phase H — Add Validation Script

Create:

```text
scripts/check_repo.py
```

The script should check at minimum:

1. public files exist;
2. no `TODO` placeholders remain;
3. no `REPLACE_WITH_*` placeholders remain;
4. README is not excessively long;
5. required project headings exist;
6. internal project-page links resolve where feasible;
7. no files from `private/` are accidentally tracked if git state is available.

The validator should print a clear PASS / FAIL summary.

Run it before completion.

---

# 12. Phase I — Evidence Audit

Before finalizing, audit every featured claim.

For each project verify:

- project purpose is correct;
- contribution wording is supported;
- technical stack is supported;
- metrics are supported;
- output status is accurate;
- project status is accurately labeled;
- research vs coursework distinction is clear;
- group work is not presented as solo work.

If uncertain:

- remove the claim;
- qualify it;
- or state the limitation.

---

# 13. Phase J — Interview Optimization Pass

Review the repository specifically as if screen-sharing during a 20-minute meeting.

Ask:

1. Can the supervisor understand the candidate's strongest work in under a minute?
2. Is the strongest project clearly first?
3. Can a technical question be answered by opening one obvious link?
4. Are implementation paths easy to find?
5. Is there unnecessary scrolling?
6. Are any sections redundant?
7. Does the wording sound like a real researcher rather than marketing copy?
8. Is it clear what the candidate personally did?
9. Are limitations acknowledged?
10. Does the portfolio invite conversation rather than force a presentation?

Revise until the answer is yes.

---

# 14. Writing Style

Use concise professional English.

Preferred tone:

- technical;
- factual;
- direct;
- modest;
- research-oriented.

Avoid phrases such as:

- cutting-edge;
- groundbreaking;
- revolutionary;
- highly advanced;
- state-of-the-art, unless genuinely justified;
- leveraged;
- spearheaded, unless specifically warranted;
- passionate about;
- demonstrated exceptional.

Prefer:

- implemented;
- designed;
- evaluated;
- analyzed;
- collected;
- compared;
- reproduced;
- investigated;
- measured;
- built;
- tested.

---

# 15. Completion Criteria

The task is complete only when:

- project inventory has been performed;
- strongest 2–3 projects have been selected;
- README is fully populated;
- project pages are fully populated;
- all public placeholders are removed;
- exact technical deep-dive paths are included;
- project links are valid where accessible;
- interview cheatsheet is created;
- `.gitignore` protects private material;
- validator exists;
- validator passes;
- unsupported claims have been removed;
- README is optimized for a 20-minute supervisor interview.

---

# 16. Final Output

After completing the work, provide a concise completion summary containing:

1. featured projects selected;
2. files created or modified;
3. any claims intentionally softened because evidence was incomplete;
4. any unresolved issue that genuinely requires human verification;
5. the validator result.

Do not produce a long report.

The repository itself is the deliverable.
