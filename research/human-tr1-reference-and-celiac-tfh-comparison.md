# Human Tr1 reference atlas and celiac Tfh-like cell comparison

**Purpose:** define a defensible computational comparison between human antigen-induced Tr1 cells and CD4 T-cell states in celiac duodenal tissue. This is an analysis plan, not a completed reanalysis.

## Why this dataset matters

Cepika et al. (2026; LIT-0078) provide a human Tr1 reference built from antigen-induced, alloantigen-specific T-allo10 cells and associated control populations. The study combines RNA expression, chromatin accessibility, TCR profiling and CRISPR-based functional genomics. It identifies IRF4, BATF and MAF as important regulators of human Tr1 differentiation, phenotype and function, and derives a multigene Tr1 signature.

The study reports Tr1-associated expression/accessibility involving genes including **IL10, CTLA4, LAG3, PDCD1, CXCR6, MAF, IRF4, RBPJ, ZEB2, TOX2 and BHLHE40**, alongside cytotoxic/effector-associated features such as granzymes and CCL5. This is not a simple anti-inflammatory marker set. Tr1 identity is a coordinated, context-dependent program with both regulatory and effector-like components.

**Important sample-design caveat:** GEO lists 28 samples in GSE261033, but these are not 28 independent human donors. The single-cell multiome subset includes paired gene-expression/ATAC libraries from two healthy donors and one patient sampled nine months after T-allo10 infusion and allo-HSCT, plus in-vitro differentiation time points (days 0, 3, 6 and 9) largely represented by technical/biological replicate libraries. The broader paper includes additional donor-derived assays and functional-genomics experiments, but the celiac cross-study comparison must treat the multiome reference as a small, specialized reference—not a population-scale atlas.

The authors explicitly note that Tr1 signatures overlap TH1, Tfh, Tph and other activated CD4 states, and that predicted tissue Tr1 clusters require careful annotation and functional validation. This caveat is central to the celiac comparison: a high score is a candidate Tr1-like transcriptional state, not proof of suppression.

## Relevant public reference data

- **GSE261033:** scMultiome subseries for the Cepika et al. human Tr1 study. GEO reports RNA/ATAC modalities and linked TCR datasets; the series includes in-vitro differentiation time points and reference samples. The GEO page lists 28 samples and a 7.4-GB raw supplementary archive.
- **GSE333877:** umbrella/superseries for the broader study, grouping multiple subseries. Do not count it as an independent biological cohort from GSE261033.
- **GSE252545:** celiac duodenal single-cell and Visium spatial atlas (FitzPatrick et al. 2025), including active, treated and control tissue.
- **GSE252762:** celiac single-cell/TCR/CITE-seq dataset (Kornberg et al. 2023), with IEL and immune-cell states.

GEO and BioProject pages can expose different subseries and umbrella accessions. Use the accession on the publication's data-availability statement (GSE261033) as the direct Tr1 multiome reference; retain GSE333877 only as the umbrella record.

## What the comparison can answer

1. Do celiac mucosal Tfh-like CD4 cells express a subset of the human Tr1 regulatory program?
2. Is any overlap concentrated in a distinct subcluster, rather than being a generic activation signal shared by many CD4 cells?
3. Do candidate Tr1-like cells co-occur with B cells, APCs or Tregs in the spatial lymphoid aggregates described in celiac tissue?
4. Are the candidate cells present in active disease, treated disease, or both?
5. Which regulatory modules are absent or weak in celiac Tfh-like cells compared with the human Tr1 reference?

It cannot establish that the same gluten-specific TCR clonotypes transition from Tfh-like to Tr1 states. It also cannot establish antigen specificity or suppressive function in the celiac atlas unless those were measured directly.

## Recommended analysis design

### A. Build two independent signatures

**Signature 1 — human Tr1 reference.** Start with the published Cepika et al. Tr1 signature and the authors' cell labels/processed data. Do not construct an ad hoc signature from a short marker list. Retain the paper's negative/comparator populations and the genes that distinguish Tr1 from activated conventional CD4 cells.

**Signature 2 — celiac helper-cell states.** Reproduce the published celiac annotations first. Separately score Tfh-like CD4, Treg, other activated CD4 and candidate Tr1-like states. Do not merge study-specific annotations prematurely.

### B. Score with safeguards

- Use the published gene-level signature where available; record the exact version and gene universe.
- Score within CD4 cells and compare against matched activated CD4, Tfh-like and FOXP3+ Treg comparators.
- Use donor-level pseudobulk or donor-aware mixed models. Cells are not independent biological replicates.
- Report signature components, not only a single aggregate score.
- Check whether the signal is driven by generic activation genes, interferon response, cytotoxicity or cell-cycle effects.
- Perform sensitivity analyses excluding shared activation-associated genes (for example, genes that also rise in activated Tregs or Tfh cells).
- Use rank-based scoring and matched-gene-set controls; account for gene detection and platform differences.
- Treat RNA-only comparison as lower-confidence than matched RNA-plus-accessibility evidence.

### C. Bring in spatial context

Use GSE252545 to ask whether candidate Tr1-like CD4 signatures occur in lymphoid aggregates and whether they are spatially adjacent to B-cell/APC-rich regions. Visium spots are mixtures; use deconvolution or cell-type enrichment estimates and retain uncertainty. Spatial proximity is not proof of cell-cell suppression.

### D. Use TCR evidence only for what it can support

Where paired TCR data exist, compare clonotype distributions within each dataset and ask whether the same clonotypes occupy multiple states within that cohort. Do not infer cross-study clonotype continuity from unrelated donors or non-overlapping repertoires. TCR sequence alone does not establish gluten specificity without validated peptide-HLA recognition.

## Interpretation rules

| Observation | Permitted interpretation | Not permitted |
|---|---|---|
| Celiac Tfh-like cells score higher for Tr1 signature than other activated CD4 cells | A subset may share a Tr1-like molecular program | They are Tr1 cells or are suppressive |
| Signal includes IL10/CTLA4/LAG3 plus regulatory chromatin features | Stronger evidence of a regulatory-like state | Stable lineage conversion has occurred |
| Candidate cells are in lymphoid aggregates near B cells | Spatially compatible with a local regulatory/helper niche | They induce Bregs or suppress B-cell help |
| Same clonotypes appear in multiple states within one donor | Compatible with state plasticity or shared clonal ancestry | Direct Tfh-to-Tr1 conversion is proven |
| Candidate signature persists in treated tissue | Candidate regulatory-like state is detectable after treatment | It mediates clinical tolerance |

## Critical limitations

1. **Model mismatch:** the Tr1 reference is alloantigen-induced, not gluten-specific and not generated in celiac tissue.
2. **Small biological reference cohort:** the human Tr1 study includes limited donor numbers; multiple cells/time points do not substitute for independent donors.
3. **Activation overlap:** IRF4, BATF, PDCD1, CTLA4 and other genes can be shared with activated conventional CD4/Treg states.
4. **Tissue mismatch:** peripheral/in-vitro Tr1 cells and intestinal lymphoid aggregates have different cytokines, antigen-presenting cells and tissue signals.
5. **No lineage tracing in celiac:** transcriptomic similarity cannot prove conversion of a pre-existing gluten-specific memory clone.
6. **No functional suppression readout in the celiac atlas:** a functional assay remains essential.

## Experimental bridge if a candidate state is found

A future human ex-vivo study would need to isolate validated gluten-specific CD4 cells and compare Tfh-like and non-Tfh memory subsets. Track TCR clonotypes and state transitions during a tolerogenic differentiation protocol, then test suppression of cognate APC and responder-cell activation. After removing the inducing conditions, assess persistence of the molecular program and suppressive function. Include unrelated antigen responses and epithelial/IEL injury readouts to distinguish antigen-specific regulation from generalized immunosuppression.

This is a proposed research design only; it is not a recommendation for patient gluten exposure or self-experimentation.

## Primary sources and data

- Cepika et al. 2026, *Science Advances*, DOI: https://doi.org/10.1126/sciadv.aec6358
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- GEO scMultiome: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033
- GEO superseries: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333877
- Celiac spatial atlas: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252545
- Celiac IEL/TCR/CITE-seq: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252762
