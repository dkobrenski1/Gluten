# Functional division of labor among human Tr1 transcription factors

**Date:** 2026-12-07  
**Evidence:** Cepika et al., Science Advances (2026), primary human antigen-induced Tr1 study; CRISPR knockout and transient CRISPRa experiments. This is an alloantigen/DC-10 culture model, not celiac-specific evidence.

## Main result

The study's IRF4, BATF and MAF perturbations do not support treating these transcription factors as interchangeable or as a single undifferentiated master-regulator module. Their observed effects separate into partially distinct functions:

| Factor | Perturbation result in human T-allo10 Tr1 system | Interpretation and caveat |
|---|---|---|
| IRF4 | Knockout reduced Tr1 frequency, LAG3 and CTLA-4 expression, and responder-T-cell suppression. It also reduced overall T-allo10 expansion. | Strong evidence for a role in Tr1 differentiation/fitness and suppressive phenotype. Some effects may be mediated partly through proliferation/metabolism; the authors discuss this limitation. |
| BATF | Knockout reduced granzyme B expression and affected LAG3/CTLA-4/granzyme B expression in memory CD4 cells, but did not significantly reduce Tr1 frequency or CTLA-4 in Tr1 cells. | Supports a role in effector/cytotoxic features and selected activation-associated markers, not a simple requirement for Tr1 differentiation. |
| MAF | Knockout reduced IL-10 production, but did not significantly alter Tr1 differentiation, LAG3/CTLA-4 expression or the suppression assay in that experiment. | MAF contributes to IL-10 output, but IL-10 is not the sole suppressive mechanism in this system. Functional redundancy or assay context may matter. |

The study also reports transient MAF overexpression via CRISPRa, which increased IL-10 and Tr1 yield in vitro. This is an early mechanistic result, not evidence that MAF overexpression alone produces stable, safe, gluten-specific tolerance.

## BHLHE40: expression is not equivalent to necessity

BHLHE40 is enriched in the Cepika Tr1 expression/chromatin analyses, but earlier human work found that it can repress IL-10 and increase IFN-gamma in naïve CD4 cells. Its knockout increased IL10 in that system, and BHLHE40 was dispensable for in-vitro Tr1 differentiation. Overexpression could induce CD49b/LAG3 while promoting IFN-gamma. This is a direct warning against selecting engineering targets from marker enrichment alone.

## Consequences for celiac tolerance research

1. Score regulatory identity, IL-10 output, checkpoint phenotype, cytotoxic machinery and suppressive function as separate dimensions.
2. Do not infer stable tolerance from high MAF, IRF4, BATF or BHLHE40 expression alone.
3. A putative engineering strategy should preserve or create the desired suppressive function while avoiding harmful epithelial cytotoxicity and excessive inflammatory IFN-gamma.
4. Test whether regulatory function persists after antigen withdrawal and inflammatory re-challenge; the Cepika experiments do not establish durable gluten tolerance.
5. Test target-resolved suppression: effects on gluten-presenting APCs and pathogenic gluten-reactive CD4 cells must be distinguished from effects on epithelial cells.
6. Treat the role of IL-10 as important but not sufficient: MAF knockout reduced IL-10 without eliminating suppression in the assay used.

## Relevance to the computational plan

The candidate Tr1 classifier should not collapse transcription factors into a single master-regulator score. Keep separate modules for (a) IRF4-associated differentiation/fitness and checkpoint phenotype, (b) BATF-associated cytotoxic/activation features, (c) MAF/IL-10 output, and (d) BHLHE40-associated context-dependent IFN-gamma/IL-10 balance. Evaluate each against the exact published gene signature, chromatin accessibility, donor recurrence and functional evidence. Do not use TF expression as a substitute for TF activity or perturbation evidence.

## Primary sources

- Cepika et al. 2026, “Epigenetic landscape, key transcriptional regulators, and in vivo identification of human Tr1 cells.” Science Advances 12, eaec6358. DOI: 10.1126/sciadv.aec6358. https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- “BHLHE40 Regulates IL-10 and IFN-gamma Production in T Cells but Does Not Interfere With Human Type 1 Regulatory T Cell Differentiation.” PMID: 34305917. https://pubmed.ncbi.nlm.nih.gov/34305917/
