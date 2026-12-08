# Antigen-resolved gluten-specific CD4 states: implications for tolerance research

**Status:** literature synthesis and analysis design; no raw-data reanalysis claimed.

## Why this study changes the project

Jones et al. 2026 (LIT-0085) profiled 3,317 single cells from four HLA-DQ2.5-positive celiac donors, six days after wheat challenge. Cells were sorted with DNA-barcoded HLA-DQ2.5 dextramers for four immunodominant gliadin epitopes, with paired TCRαβ, transcriptome, antibody tags, donor identity and epitope specificity assigned at single-cell level.

Main findings:
- Most gluten-specific CD4 cells had activated effector-memory, Th1-like features.
- A small classical FOXP3+CD25hiCD127lo Treg cluster was present (~2% of gluten-specific cells overall).
- A small cytotoxic CD4 population expressed EOMES, GZMK and GZMA.
- These cell states appeared across epitope specificities; the epitope did not rigidly dictate a particular lineage.
- TCR clonotype clusters did not map cleanly to transcriptional clusters.
- Donor identity explained substantial transcriptional variation.
- Canonical Tfh markers (CXCR5, BCL6, TOX2, IL21, CXCL13, CD200) were minimally expressed in these circulating gluten-specific cells in this cohort.

This is valuable because these cells are confirmed gluten-specific, rather than inferred from bulk or tissue transcriptomic annotations.

## What it does and does not say about regulation

The study detected a classical FOXP3-associated Treg-like cluster. One donor had a higher relative Treg frequency (6.9% of that donor's gluten-specific cells), lower IFN-γ production in vitro and milder symptoms after challenge. This is an interesting signal, not a validated protective association: only four donors were studied, one contributed most cells, and the association was not statistically conclusive.

The authors contrast their ~2% classical Treg-like estimate with an earlier report of up to 80% FOXP3+CD39+ cells after antigen stimulation. These are not necessarily contradictory estimates of the same population. Antigen-induced activation assays, ex-vivo sorting, gating strategy, marker definitions, timing and the distinction between marker expression and stable suppressive function can produce very different denominators. Neither percentage should be treated as the true fraction of functional regulatory gluten-specific cells without harmonized direct assays.

The newly identified Treg-like population is not Tr1 by definition. It is predominantly a classical FOXP3/IL2RA-high, IL7R-low program. The dataset offers an opportunity to test whether a separate subset carries the human Tr1 molecular signature from Cepika et al. 2026 (LIT-0078), but a signature score cannot establish suppressive function.

## Blood versus intestinal tissue

The absence of a strong canonical Tfh signature in circulating gluten-specific CD4 cells in this post-challenge cohort does not refute Tfh-like populations found in celiac intestinal tissue and lymphoid aggregates by FitzPatrick et al. 2025 (LIT-0082).

The studies ask different questions:
- Jones et al.: which circulating CD4 cells mobilized after challenge bind defined gluten peptide-HLA complexes?
- FitzPatrick et al.: which cell states and spatial niches exist in duodenal tissue across active, treated and control disease?

Tissue Tfh-like cells may not be faithfully represented in the mobilized peripheral blood sample; CXCR5 can also be reduced in active celiac disease. We should not equate these populations or assume they share antigen specificity without direct evidence.

## Revised working model

The strongest current interpretation is that antigen recognition and cell state are partially separable:
1. TCR sequence and peptide-HLA specificity determine which gluten antigen a cell can recognize.
2. They do not appear to rigidly determine whether the cell occupies a Th1-like, Treg-like or cytotoxic transcriptional state.
3. Donor and tissue context may influence the state adopted by antigen-specific clones.
4. Therefore, a tolerance strategy may need to alter the differentiation environment and regulatory program, not merely target one epitope or TCR motif.

This is consistent with—but does not prove—the idea of reprogramming antigen-experienced cells.

## New hypotheses

**H77 — Context-dependent state control.** Within gluten-specific CD4 cells, donor and tissue context contribute more to effector/regulatory state than epitope identity alone. Confidence: moderate for the observed blood snapshot; mechanism and generalizability remain uncertain.

**H78 — A Tr1-like minority may be hidden within antigen-resolved gluten-specific CD4 cells.** The Jones dataset can be scored against the human Tr1 multiomic signature from Cepika et al. Confidence: low until direct analysis; activated-cell overlap is a major confounder.

**H79 — Tissue Tfh-like cells and circulating gluten-specific Th1-like cells are compartmentally distinct states.** Their relationship may involve trafficking or state transitions, but existing cross-sectional studies cannot establish this. Confidence: low-to-moderate as a testable model.

## Recommended reanalysis: the most direct next computational experiment

Use the processed data and code from the Jones study (Zenodo DOI 10.5281/zenodo.20721145) and compare them with the human Tr1 reference from GSE261033.

1. Reproduce the authors' donor, epitope and transcriptional cluster annotations before any new scoring.
2. Apply the published Cepika human Tr1 signature to Jones cells, using matched activated conventional CD4, Th1-like, classical FOXP3+ Treg and cytotoxic CD4 comparators.
3. Report module components separately (IL10-associated regulation, checkpoint/costimulation, transcriptional regulators, tissue-homing and cytotoxic modules); do not collapse them into a single score without validation.
4. Test donor-level patterns first. The four donors—not 3,317 cells—are the biological replication units.
5. Repeat after removing generic activation, interferon-response and cytotoxic genes from the Tr1 signature.
6. Check whether any candidate Tr1-like signal occurs in multiple donors and across more than one epitope-specific population.
7. Compare the result with the celiac spatial atlas only as a separate tissue-level analysis; do not infer shared clonotypes across unrelated cohorts.
8. If a candidate population is identified, prioritize functional suppression assays and lineage tracking rather than relabeling it from RNA alone.

## Data sources

- Jones et al. 2026 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13632718/
- Processed single-cell GEX/TCR data and code: https://doi.org/10.5281/zenodo.20721145
- Raw reads: https://www.ncbi.nlm.nih.gov/sra/?term=PRJNA1484625
- Cepika et al. 2026 human Tr1 multiome: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033
- FitzPatrick et al. 2025 celiac spatial atlas: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252545

## Further refinement — antigen recognition motifs and cell-state plasticity

A closer reading of the full 2026 paper adds an important second axis to the analysis. Jones et al. identify CDR3 sequence motifs associated with recognition of each of the four DQ2.5-restricted epitopes and cross-reactivity. These motifs are informative about **what a T cell recognizes**. However, the authors found that TCR-defined clusters mapped across multiple gene-expression clusters and did not preferentially associate with a particular transcriptional state. In this cohort, antigen-recognition specificity and effector/regulatory state were therefore partly separable.

This strengthens the rationale for a two-axis model:
- **Recognition axis:** paired TCRαβ sequence, validated peptide-HLA binding, epitope specificity and cross-reactivity.
- **State/function axis:** Th1-like, classical Treg-like, cytotoxic or candidate Tr1-like program, plus direct functional phenotype.

Do not infer a cell's regulatory potential from its TCR motif, or infer antigen specificity from its transcriptional cluster. For therapeutic engineering, this suggests that antigen targeting and regulatory programming are distinct design problems: a defined TCR may provide specificity, but does not by itself ensure a stable regulatory phenotype.

The study also confirms that the classical FOXP3-associated Treg-like cluster (cluster 6) was found across donors and multiple epitope specificities, while the small cytotoxic cluster (cluster 7) was enriched for EOMES, GZMK, GZMA, CCL4 and NKG7. The Treg-like cluster had FOXP3, IL2RA, IKZF2, TIGIT and low IL7R. Neither cluster was functionally validated as a durable regulatory lineage by the single-cell data alone. The 6.9% Treg-like fraction in one donor and its lower IFN-gamma/milder symptom pattern remains exploratory and underpowered.

### Additional hypothesis

**H80 — Antigen recognition and regulatory state are separable engineering axes.** In gluten-specific CD4 cells, TCR sequence motifs predict peptide-HLA recognition/cross-reactivity more strongly than they predict transcriptional state. A tolerance platform may therefore need to combine a validated antigen-recognition module with an independently controlled and stabilized regulatory program. Confidence: moderate for the observed four-donor blood dataset; broader generality and therapeutic implications remain unproven.

### Updated computational requirements

When the Zenodo data become available:
1. Reproduce epitope/TCR motif assignments and author cell-state clusters separately.
2. Quantify the association between TCR motif/epitope and transcriptional state using donor-aware models.
3. Avoid cell-level significance tests that treat thousands of cells as independent.
4. Check whether any candidate Tr1-like score is associated with specific TCR motifs after accounting for donor and activation state.
5. Preserve cross-reactive α1a/ω1 cells as a distinct antigen-recognition category rather than forcing each cell into one epitope label.
6. Treat the single rare α2/ω2 cross-reactive clone as an observation, not a stable frequency estimate.

