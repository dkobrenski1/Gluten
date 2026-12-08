# Human Tr1 signature: source definition, functional caveats, and celiac transfer test

**Primary reference:** Cepika et al. 2026, *Epigenetic landscape, key transcriptional regulators, and in vivo identification of human Tr1 cells*. Science Advances 12(28):eaec6358. DOI 10.1126/sciadv.aec6358. PMID 42430483; PMCID PMC13353415.

- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- GEO umbrella: GSE333877
- RNA-seq: GSE333496 / BioProject PRJNA1471185
- ATAC-seq: GSE333876 / BioProject PRJNA1473148
- scMultiome: GSE261033 / BioProject PRJNA1084855

## What the published Tr1 signature actually is

The authors selected genes significantly up- or down-regulated in antigen-induced Tr1 cells relative to other CD4 T cells, requiring agreement between single-cell data and their earlier bulk RNA-seq dataset. The resulting core signature contains **68 commonly up-regulated and 13 commonly down-regulated genes** (Table S12). They then expanded the down-regulated list with eight canonical markers used to exclude competing CD4 lineages:
- FOXP3 and IKZF2: FOXP3+ Treg
- RORC, IL23R and CCR6: Th17
- BCL6 and CXCR5: Tfh
- GATA3: Th2

This means the classifier is not simply a positive marker list. It is a positive Tr1-associated program plus a negative lineage-exclusion program. Do not collapse these into one undifferentiated score. Exact Table S12 gene membership, direction and overlap of the expanded exclusions still need extraction from the official supplement before implementing a faithful score.

## Experimental reference and transfer limitations

The in-vitro reference Tr1 cells were induced in T-allo10 cultures using allogeneic tolerogenic DC-10 and IL-10, then sorted using CD49b/LAG3. The antigen is alloantigen, not gluten. The authors compared these cells with parental CD4 cells, non-Tr1 cells from T-allo10 cultures, and effector cells from T-allo cultures.

The scRNA/TCR differentiation experiment profiled two T-allo10 products and 4,508 cells after QC. Its in-vitro Tr1 cluster showed clonal expansion. This is useful for understanding antigen-induced Tr1 differentiation, but is not a gluten-specific reference.

The separate GSE261033 scMultiome series has 28 samples and combines:
- In-vitro differentiation time points (day 0, 3, 6 and 9) from two donors, with gene-expression and ATAC assays;
- Two healthy donor peripheral-blood samples;
- One patient sample at nine months after T-allo10 infusion and allogeneic hematopoietic stem-cell transplantation (allo-HSCT).

The patient sample is therefore not an isolated test of Tr1 persistence: allo-HSCT, underlying leukemia, treatment context and infused cells are inseparable in this single patient. The authors identify a candidate Cytotoxic/Tr1 cluster but explicitly note it may contain a mixture of Tr1 and cytotoxic/Th1 cells. Do not treat this cluster as a definitive in-vivo lineage ground truth.

## Functional-genomics results: different regulators control different outputs

The CRISPR experiments provide a useful division of labor:
- **IRF4 knockout:** reduced Tr1 frequency, LAG3/CTLA-4 phenotype and suppression; total T-allo10 expansion also fell. This supports a role in differentiation/fitness and suppressive function, but makes it difficult to attribute the entire effect to a specific maintenance program.
- **BATF knockout:** reduced granzyme B, but did not significantly reduce Tr1 differentiation. BATF therefore contributes to a cytotoxic effector module, not simply Tr1 identity.
- **MAF knockout:** reduced IL-10 production but did not significantly alter Tr1 frequency, LAG3/CTLA-4 or the measured suppression assay. IL-10 is important but is not the only suppressive mechanism in this model.
- **MAF CRISPR activation:** transient overexpression (reported as 3–5 days) increased IL-10 and Tr1 yield after differentiation. This is an induction result, not proof of stable reprogramming after the perturbation ends.

These results argue against a single-master-switch model. A plausible working model is a coordinated regulatory state with separable modules for differentiation/fitness (IRF4), cytotoxic machinery (BATF), and IL-10 output (MAF), embedded in a wider antigen/APC/cytokine context. This remains a model to test in celiac-relevant systems.

## Recommended scoring architecture for gluten-specific celiac cells

When the Jones et al. 2026 processed data are obtained, score at least four separate axes, with donor-aware summaries:

1. **Positive Tr1 reference module:** the exact 68 up-regulated Table S12 genes, preserving published directions.
2. **Lineage-exclusion module:** the 13 core down-regulated genes separately from the eight added canonical lineage markers. Report the exact overlap once extracted.
3. **Activation/inflammation module:** distinguish activation and IFN-response genes from the putative regulatory program. Activation is not evidence against Tr1 identity, but can dominate a generic expression score.
4. **Cytotoxic module:** separate granzyme/perforin/NKG7-like cytotoxicity from regulatory features. Do not assume cytotoxicity is incompatible with Tr1; assess target specificity and function separately.

Analytical safeguards:
- Treat donor, not cell, as the primary independent biological unit.
- Report per-donor results before pooled cell-level summaries; four celiac donors are a very small cohort.
- Stratify or adjust for epitope and activation state where sample metadata permit.
- Compare gluten-specific cells with the full CD4 background and appropriate effector/Treg reference clusters.
- Use module scores as candidate-state evidence only. No expression score demonstrates suppression, lineage stability or protection of intestinal epithelium.

## What this advances

The paper gives us a concrete, reproducible reference architecture rather than a loose list of canonical markers. It also demonstrates that Tr1 biology is modular: perturbing MAF, BATF and IRF4 has distinct effects. The most important next step is to extract the exact supplement tables and then apply a donor-aware, multi-axis analysis to the gluten-dextramer dataset. No claim is made here that celiac gluten-specific cells have been reprogrammed or that durable tolerance has been achieved.
