# Project Plan

**Version:** 0.1 — draft  
**Date:** 2026-12-07

## 1. North star

Explore how celiac disease might be durably prevented from activating in response to gluten by restoring antigen-specific immune tolerance, or through another mechanism that safely achieves the same clinical outcome.

The project should not assume that one pathway or intervention will be sufficient. It should investigate the disease as a connected biological system and evaluate what is known, what remains uncertain, and what could be tested.

## 2. Working approach

Run two complementary tracks:

- **Scientific track:** understand the disease, catalog evidence and interventions, identify knowledge gaps, and develop testable hypotheses.
- **Engineering track:** build only the software and AI tooling that makes the scientific work faster, more reproducible, and easier to audit.

The scientific track leads. Avoid building a complex AI platform before the research workflow is understood.

## 3. Proposed 10-week plan

This is a starting schedule, not a commitment. Adjust it to available time and findings.

| Phase | Weeks | Work | Deliverable |
|---|---:|---|---|
| Foundation | 1–2 | Define scope, source strategy, data schema; collect foundational literature | Research corpus and source register |
| Disease biology | 3–4 | Map mechanisms from gluten exposure to immune response and tissue injury | Mechanism map and evidence summaries |
| Treatment landscape | 5–6 | Review past/current therapeutic strategies and clinical outcomes | Treatment and trial matrix |
| AI research assistant | 7–8 | Prototype literature retrieval, structured extraction, and cited synthesis | Small working research assistant |
| Hypotheses and review | 9–10 | Identify gaps, generate and challenge hypotheses, prioritize experiments | Ranked hypotheses and milestone report |

A reasonable initial planning assumption is a modest part-time effort (for example, several hours per week). Confirm actual time and budget before committing to a schedule or paid infrastructure.

## 4. Milestone 1: establish the scientific foundation

### A. Literature collection

Start with high-quality reviews and landmark primary studies, then expand to recent mechanistic papers and clinical publications. Search PubMed and Europe PMC; use ClinicalTrials.gov for registered studies. Capture DOI, PMID, title, authors, publication date, study type, model/population, and source URL.

Do not set a paper-count target as a proxy for quality. A few hundred well-classified papers may become useful, but relevance, deduplication, and evidence quality matter more than volume.

### B. Disease mechanism map

Build a connected map covering, at minimum:

- Gluten proteins, digestion, and immunogenic peptides
- TG2-mediated deamidation
- HLA-DQ2/DQ8 antigen presentation
- Gluten-reactive CD4+ T-cell activation and downstream immune responses
- B-cell/antibody responses and other immune-cell contributions
- Epithelial stress, barrier function, and intestinal tissue injury
- Regulatory mechanisms, tolerance, and immune memory
- Healing after gluten withdrawal and factors affecting recovery

For each link, record evidence strength, model type, uncertainty, and references.

### C. Treatment and trial landscape

Catalog approaches by intended mechanism rather than by name alone. Include dietary/enzyme approaches, barrier protection, TG2 inhibition, antigen-specific immune strategies, immune modulation, and other relevant approaches.

For each candidate, capture:
- Mechanism and intended clinical benefit
- Development stage and trial identifiers
- Study population, design, endpoints, and duration
- Published results and safety findings
- Limitations, negative findings, and unresolved questions
- Source and date last verified

Candidate programs sometimes discussed in the field (for example, TG2 inhibitors, antigen-specific tolerance approaches, and immune-modulating biologics) are leads for investigation, not assertions about current status or efficacy. Verify each program against primary sources before recording conclusions.

### D. Research questions and hypotheses

Generate questions only after reviewing the evidence. For each hypothesis, specify:
- The biological mechanism
- Supporting evidence and counterevidence
- What is novel or unresolved
- A falsifiable prediction
- A practical experiment or analysis that could test it
- Safety and translation considerations
- Confidence and major assumptions

## 5. AI/software development plan

Start with existing language models and retrieval tools; do not train a model initially. Build a minimal workflow that can:
1. Search and retrieve source documents.
2. Extract structured metadata and study characteristics.
3. Summarize findings with passage-level source references.
4. Compare studies and identify contradictions.
5. Draft evidence tables and candidate questions.
6. Run a critical-review pass that actively looks for disconfirming evidence.

A prototype could use Python, a lightweight database, and a simple web interface. Choose specific components after the first manual research workflow exposes the bottlenecks.

## 6. Prioritization framework

Score candidate research questions or hypotheses on:
- Biological plausibility
- Strength and consistency of evidence
- Novelty / degree to which the question is unresolved
- Testability and availability of models or data
- Potential clinical impact
- Safety and feasibility of translation

Keep scores explainable. Do not let a numeric score conceal weak evidence or major assumptions.

## 7. Deliverables

- Research source register and literature summaries
- Mechanism map
- Treatment and clinical-trial matrix
- Research-question backlog
- Hypothesis dossiers with counterarguments and proposed tests
- Reproducible scripts and documented AI prompts/workflows
- Milestone reports and decision history

## 8. What success looks like

Near-term success is a reliable, useful map of the evidence and a prioritized set of high-quality unanswered questions—not a claim of discovering a cure. Long-term success would be contributing a credible, testable research direction that qualified scientists can evaluate.

## 9. Open planning decisions

See [DECISIONS.md](DECISIONS.md). Confirm scope, weekly time, budget, and the desired balance between scientific investigation and software development before locking the schedule.
