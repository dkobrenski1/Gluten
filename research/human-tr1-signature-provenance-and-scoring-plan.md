# Human Tr1 signature: provenance, interpretation and celiac scoring plan

**Status:** literature-derived analysis specification; exact supplementary gene list still needs extraction and independent verification. No celiac single-cell data have been reanalyzed.

## Primary reference

Cepika et al. 2026, *Epigenetic landscape, key transcriptional regulators, and in vivo identification of human Tr1 cells*, Science Advances 12, eaec6358. DOI: 10.1126/sciadv.aec6358; PMID 42430483; PMCID PMC13353415.

The study defines a Tr1 expression signature by intersecting genes differentially expressed in antigen-induced Tr1 cells versus other cells in both its single-cell dataset and previously published bulk RNA-seq data. The article reports **68 commonly up-regulated and 13 commonly down-regulated genes** (Table S12). It then expands the down-regulated side with canonical lineage-exclusion markers: FOXP3 and IKZF2 (FOXP3+ Treg), RORC, IL23R and CCR6 (Th17), BCL6 and CXCR5 (Tfh), and GATA3 (Th2). Therefore, do not casually describe the published signature as a 73-gene set: 68 + 13 = 81 core shared DEGs, with a further eight named lineage-exclusion genes added to the negative set in the described expanded classifier. The exact full table should be extracted from Table S12 before implementation, and any overlaps checked rather than assumed.

The paper also reports a separate initial single-cell contrast with 90 genes up-regulated in its Tr1 cluster (Table S5). That 90-gene set is not interchangeable with the later cross-platform 68/13 signature. The exact gene symbols and overlaps among Table S5, the 81 core genes and the expanded classifier must be checked directly in the supplementary tables before implementation.

The authors used the signature with ScType for cell annotation. They caution that Tr1 features overlap with Th1, TEMRA, Tfh and Tph states, that non-CD4 cells should be removed before classification, and that predicted Tr1 populations require functional validation. The signature is a classifier aid, not a substitute for suppressive-function evidence.

## Biological interpretation of the reference

The study's evidence is stronger than a marker-only proposal because it combines:
- antigen-induced human Tr1 differentiation;
- bulk and single-cell transcriptomic comparisons;
- chromatin accessibility and transcription-factor motif analyses;
- CRISPR functional-genomics evidence implicating IRF4, BATF and MAF in Tr1 differentiation, phenotype and function;
- application of the signature to independent human and mouse datasets.

Important nuance: not every candidate regulator is Tr1-exclusive. IRF4 and BATF are also found in activated FOXP3+ Tregs; CTLA4 and other activation/checkpoint genes are shared. Tr1-enriched cells also express IFNG and cytotoxic-associated genes such as GZMA/GZMB, so cytotoxicity alone cannot exclude Tr1 identity. However, the paper's direct Tr1-versus-Th1 comparison found higher GZMH, FCRL6, FGFBP2, NKG7 and PRF1 in Th1 cells, while Tr1 cells were relatively enriched for LAG3, LGMN, CTLA4, FURIN and MAF. This suggests a useful discriminating contrast: cytotoxic genes should be interpreted as a pattern and relative balance, not a binary Tr1 exclusion. Conversely, IL10, LAG3, CTLA4 or MAF alone cannot establish Tr1 identity.

Reported Tr1-enriched features include LAG3, ITGA2, CTLA4, FURIN, TGFB1, MAF, BHLHE40, NFIL3, PRDM1, RBPJ, ZEB2, CCL5, CXCR6, GZMA and GZMB. In the direct Tr1-versus-activated-Treg comparison, BHLHE40, MAF, NFIL3, RBPJ, ZEB2 and RUNX2, plus CCR5, ITGA2, PDCD1, CCL5, CCL3, GZMA, GZMB, IL10, IFNG and IL21, were reported as Tr1-upregulated. IRF4, BATF, VDR and TOX2 were shared with activated Treg-like cells in parts of the analysis. These are illustrative reported features, **not a replacement for the exact Table S12 gene set**.

## Proposed celiac analysis: staged scoring rather than one opaque label

### Stage 0 — obtain exact source signature
1. Retrieve Cepika et al. Table S12 and Table S5 from the publisher supplement or a source-code/data release.
2. Preserve the 90-gene single-cell set, 68/13 cross-platform core, and expanded ScType classifier as separate objects.
3. Preserve exact symbols, direction, source contrast, thresholds and any ScType weights.
4. Record genome annotation and symbol-mapping decisions.
5. Store source-attributed gene-set files; do not manually reconstruct missing genes from figures or marker descriptions.

### Stage 1 — reproduce reference behavior
- Reproduce the paper's published scoring/ScType approach as closely as possible.
- Verify positive and negative gene detection rates in each dataset.
- Assess sensitivity to sparse single-cell expression and gene-symbol/version mismatches.
- Keep the original published signature separate from any project-modified versions.

### Stage 2 — component scores in Jones et al. gluten-specific CD4 cells
Use the antigen-resolved Jones et al. 2026 dataset (3,317 dextramer-positive cells; four DQ2.5+ donors) and report distinct modules:
1. Published Tr1 positive signature.
2. Published negative lineage-exclusion signature.
3. Regulatory/cytokine features (including IL10-associated features).
4. Checkpoint/costimulation and activation.
5. Tr1-associated transcription-factor program.
6. Cytotoxic/effector program.
7. Generic TCR activation, interferon response and cell-cycle covariates.

Do not interpret a high composite score if it is driven mainly by generic activation, IFN response or cytotoxic genes. Report leave-module-out sensitivity analyses.

### Stage 3 — comparators and biological replication
- Compare candidate cells with authors' Th1-like, classical FOXP3+ Treg-like and cytotoxic CD4 states.
- Use donor-level summaries and uncertainty. Four donors are four biological units; thousands of cells do not create thousands of independent replicates.
- Check whether a candidate signal recurs across donors and across more than one peptide-HLA specificity.
- Treat epitope and clonotype as descriptive strata, not independent donor replicates.
- Do not compare blood cells directly with tissue Tfh-like populations as if they were the same compartment.

### Stage 4 — orthogonal validation
A Tr1-like RNA score is a candidate-state screen only. Stronger evidence would require some combination of:
- protein-level phenotype;
- chromatin accessibility consistent with the Tr1 regulatory program;
- antigen specificity;
- cytokine production in the relevant context;
- direct suppression of pathogenic gluten-specific responder cells;
- lineage stability after removal of the inducing environment;
- protection of intestinal epithelial targets in a relevant tissue model.

## Decision rules

- **Do not call a cell a functional Tr1 cell from RNA alone.**
- **Do not call IL10+ or LAG3+ cells Tr1 without a broader program and function.**
- **Do not equate FOXP3+ classical Tregs with Tr1 cells.**
- **Do not treat IRF4/BATF/MAF as unique identifiers.** Their causal roles in the reference study do not make their expression sufficient for lineage assignment.
- A negative result in circulating gluten-specific cells would not rule out Tr1-like cells in intestinal tissue.
- A positive result would prioritize validation; it would not show that Tr1 cells are protective in celiac disease or that pathogenic memory cells have converted.

## Data and references

- Cepika et al. 2026 paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- DOI: https://doi.org/10.1126/sciadv.aec6358
- GEO reference dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033
- Jones et al. 2026 antigen-resolved gluten-specific CD4 study: https://pmc.ncbi.nlm.nih.gov/articles/PMC13632718/
- Jones processed data DOI: https://doi.org/10.5281/zenodo.20721145

## Reference-cohort and translation caveats

GSE261033 is not a large population reference atlas. GEO lists 28 samples because the series includes paired RNA/ATAC libraries, selected healthy-donor and post-treatment patient samples, and in-vitro differentiation time points. The key in-vivo peripheral-blood multiome comparison is small: two healthy donors and one patient nine months after T-allo10 infusion and allogeneic hematopoietic stem-cell transplantation, after one healthy donor was excluded as an outlier in the paper's flow-cytometry analysis. The in-vitro time course is useful for differentiation dynamics, but it does not add independent celiac donors. Treat this as a mechanistic human Tr1 reference, not a population reference distribution.

The Tr1 cells in this study were generated/expanded in an alloantigen and transplant context. Their regulatory program is biologically informative, but the reference does not establish that gluten-specific celiac memory cells can acquire the same program, nor that such cells would function in the celiac intestinal cytokine environment.

## Current limitation

The exact Table S5/Table S12 gene lists and ScType matrix have not yet been extracted into this repository, the Zenodo Jones dataset has not been downloaded, and no comparative scoring has been run. The next implementation step is to acquire and version the exact gene list and inspect the Jones processed-data file schema before writing analysis code.
