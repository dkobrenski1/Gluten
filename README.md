# Gluten Research Project

An AI-assisted research project exploring scientifically credible paths toward restoring gluten tolerance in people with celiac disease.

## Mission

Systematically organize and analyze the celiac disease research landscape, identify important unanswered questions, and develop evidence-grounded hypotheses that could contribute to durable restoration of gluten tolerance.

The long-term aspiration is a functional cure: people with celiac disease could safely tolerate gluten without ongoing disease activity. This is an ambitious research goal, not an established capability or a promise that this project will discover a cure.

## Project principles

1. **Evidence before excitement.** Every scientific claim should be traceable to a primary source where possible.
2. **Separate evidence from interpretation.** Label established findings, emerging evidence, hypotheses, and speculation distinctly.
3. **Track negative results.** Failed trials and contradictory findings are valuable evidence.
4. **Think mechanistically.** Connect candidate interventions to the biology they are intended to change.
5. **Be clinically realistic.** Consider safety, durability, patient heterogeneity, endpoints, and translation to humans.
6. **Use AI as an assistant, not an authority.** AI-generated summaries and hypotheses require source verification and expert review.
7. **Protect people.** This is research and education, not medical advice or a substitute for clinical care.

## Where to start

- [Project status](STATUS.md) — one-page view of progress and next steps.
- [Gluten antigen and HLA epitope coverage](research/gluten-antigen-hla-epitope-coverage.md) — genotype-specific target map and implications for tolerance design.\n- [Regulatory-cell restoration and T-cell suppression](research/regulatory-cell-restoration-and-t-cell-suppression.md) — engineered Tregs, Tr1 cells, bystander suppression, and IL-15-related limitations.
- [IL-15 barrier and Treg stability](research/il15-barrier-and-treg-stability.md) — separates responder-cell resistance, regulatory-cell instability, and durability evidence.
- [IL-15 systemic immune trade-offs](research/il15-systemic-immunity-tradeoffs.md) — evaluates NK-cell and memory CD8 immune-defense risks and the local-versus-systemic distinction.
- [IL-15 signaling compartments and downstream pathways](research/il15-signaling-compartments-and-downstream-pathways.md) — maps epithelial IEL, JAK3/STAT5, Akt/STAT3/IL-21 and TGF-beta/Smad3 pathways, with a proposed experimental framework.
- [Gut-homing and tissue-adapted Tregs](research/gut-homing-and-tissue-adapted-tregs.md) — evaluates intestinal trafficking, human gut Treg heterogeneity, and modular eTreg design.
- [Antigen-presentation niches and Treg trafficking](research/antigen-presentation-niches-and-treg-trafficking.md) — maps the Peyer's patch/mesenteric lymph-node/intestinal circuit and separates lymphoid access, intestinal entry, and tissue retention.
- [eTreg manufacturability and genomic safety](research/etreg-manufacturability-and-genomic-safety.md) — examines TCR editing, genomic hazards, manufacturing choices, and proposed product-quality attributes.
- [Temporary intervention and infectious tolerance](research/temporary-intervention-and-infectious-tolerance.md) — evaluates whether transient antigen-specific interventions could recruit endogenous regulatory networks and sustain tolerance.
- [Regulatory control of gluten-specific memory](research/regulatory-control-of-gluten-specific-memory.md) — evaluates direct human evidence for Tr1/Treg suppression, persistent memory-cell quiescence, IL-15-conditioned resistance, and recent single-cell findings.
- [Reprogramming gluten-specific T cells](research/reprogramming-gluten-specific-t-cells.md) — distinguishes anergy, exhaustion and Tr1 conversion; evaluates human celiac IL-10 hyporesponsiveness and pMHCII nanoparticle reprogramming in other autoimmune models.
- [Project plan](docs/PROJECT_PLAN.md) — proposed phases and deliverables.
- [Project goals](docs/PROJECT_GOALS.md) — scope and definition of success.
- [Research strategy](docs/RESEARCH_STRATEGY.md) — scientific questions and evidence workflow.
- [AI architecture](docs/AI_ARCHITECTURE.md) — proposed technical approach.
- [Decision log](docs/DECISIONS.md) — assumptions and open decisions.
- [Data guide](data/README.md) — data organization and provenance.

- [Antigen-resolved gluten-specific CD4 states](research/antigen-resolved-gluten-specific-cd4-states.md) — analyzes the 2026 single-cell/TCR study of confirmed gluten-specific cells and defines the direct comparison with a human Tr1 reference.
- [Human Tr1 reference and celiac Tfh-like comparison](research/human-tr1-reference-and-celiac-tfh-comparison.md) — defines a cautious multiomic comparison between human antigen-induced Tr1 cells and celiac mucosal Tfh-like CD4 states.
- [Adaptive immunity and epithelial/IEL persistence](research/adaptive-immunity-and-epithelial-iel-persistence.md) — distinguishes gluten-dependent initiation, innate-like tissue injury, persistent immune remodeling, and rare refractory disease.

## Initial focus

Start with a rigorous map of celiac disease biology and the treatment landscape before building a large software system. Prioritize gluten-specific immune recognition, HLA-DQ2/DQ8-restricted T-cell responses, immune tolerance, intestinal injury and repair, and the translation of candidate therapies into clinical evidence.

## Status

The project is in its foundation and research-scoping phase. See [STATUS.md](STATUS.md) for current progress.

## Disclaimer

This repository is for research and educational purposes only. It does not provide diagnosis or treatment recommendations. Do not change a prescribed gluten-free diet or medical treatment based on material in this repository. Any proposed intervention requires appropriate preclinical, clinical, regulatory, and expert evaluation.

- [Enterocyte antigen presentation and cytotoxic IEL feedback](research/enterocyte-antigen-presentation-and-iel-feedback.md) — evaluates new human-tissue evidence for HLA-E/HLA-B interactions with IEL TCRs, epithelial HLA-II presentation to gluten-specific CD4 cells, and a proposed IFN-gamma feedback circuit.
- [IL-15 blockade clinical translation](research/il15-blockade-clinical-translation.md) — reviews phase 2a/2b anti-IL-15 trials, the negative PRV-015 primary endpoint, cytokine redundancy, tissue target-engagement hypotheses, and the next-generation TEV-53408 trial.

- [Durable reprogramming of gluten-specific memory](research/durable-reprogramming-of-gluten-specific-memory.md) — distinguishes celiac-specific human regulatory evidence from adjacent Tr1 reprogramming models and defines lineage-tracking, withdrawal, rechallenge, and tissue-protection experiments.

- [Durable reprogramming of gluten-specific memory](research/durable-reprogramming-of-gluten-specific-memory.md) — includes Tfh-to-Tr1 conversion, candidate Tr1–Breg networks, and the distinction between antigen-specific tolerance and persistent tissue remodeling.

- [Reproducible analysis utilities](analysis/README.md) — metadata-first Zenodo inspection/download script and planned donor-aware Tr1-signature comparison.
- [Antigen-resolved gluten-specific CD4 states](research/antigen-resolved-gluten-specific-cd4-states.md) — direct single-cell/TCR evidence from confirmed gluten-specific cells.
- [Public single-cell and spatial datasets](data/EXTERNAL_DATASETS.md) — GEO dataset inventory and a reproducible, donor-aware reanalysis roadmap for celiac immune and tissue-state hypotheses.

- [Human Tr1 signature provenance and scoring plan](research/human-tr1-signature-provenance-and-scoring-plan.md) — records the exact published signature structure and a staged, donor-aware analysis plan with activation and cytotoxicity controls.

- [IL-10 regulatory networks across celiac stages](research/il10-regulatory-networks-across-celiac-stages.md) — compares potential, active and treated celiac disease; examines DC-10, Tr1 and the critical distinction between regulatory-cell presence and durable tolerance.
