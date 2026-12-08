# Public celiac single-cell and spatial datasets: analysis roadmap

**Purpose:** identify public human datasets that can test the project's hypotheses about gluten-specific CD4 memory, Tr1/Treg regulation, IEL reprogramming, and persistent tissue remodeling.

This is an inventory and analysis plan, not a claim that the datasets have already been reanalyzed. Check each GEO record for updated sample annotations, processed files, publication links and licensing before analysis.

## Priority datasets

| GEO accession | Study / content | Useful modalities and cohorts | Best questions | Main limitations |
|---|---|---|---|---|
| [GSE252762](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252762) | Kornberg et al. 2023, natural-memory to cytotoxic IEL reprogramming | scRNA-seq, scTCR-seq, CITE-seq; active, treated, potential celiac, controls; five-person gluten-challenge blood subset | Which memory IEL clonotypes persist on GFD and acquire cytotoxic/NKR programs after challenge? Which CD4 activation states co-vary? | Challenge paired TCR subset is small; TCR does not identify cognate antigen; not designed to resolve gluten-specific CD4-to-Tr1 conversion. |
| [GSE252545](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252545) | FitzPatrick et al. 2025, immune-epithelial ecosystem | scRNA-seq and Visium spatial transcriptomics; active, treated and controls | Are Tfh-like CD4, B cells, Tregs and plasma cells organized into reproducible niches? Do CD8 TRM2/epithelial interactions persist in treated tissue? | Spatial spots are mixtures; inferred ligand-receptor links are hypotheses; cell identity and functional direction require validation. |
| [GSE277276](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE277276) | Richards et al. 2025, stromal support of epithelial reprogramming | Large scRNA-seq dataset: 203,555 cells from active celiac and controls | Which fibroblast states associate with epithelial progenitor shifts? Are IL-1β/IFN-γ-linked stromal circuits reproducible? | Active disease versus controls; cross-sectional; cell-cell interaction inference does not prove causality or post-treatment persistence. |
| [GSE315138](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE315138) | 2026 GEO series: single-cell RNA sequencing of active celiac and normal duodenal biopsies | scRNA-seq; active disease and controls | Independent replication of cell-state and pathway signatures | Newly public series; publication linkage and sample metadata require verification before use. |
| [GSE261033](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033) | Cepika et al. 2026, human antigen-induced Tr1 reference | scRNA/scATAC multiome, TCR and linked bulk/functional-genomics datasets; GEO lists 28 assay samples, including two healthy donors, one post-infusion patient and in-vitro time points | Build a human Tr1 reference signature and test candidate Tr1-like programs in celiac CD4 cells | 28 samples are not 28 donors; specialized alloantigen/therapy setting; in-vitro differentiation time points; limited biological reference; activation-state overlap; not a celiac cohort. GSE333877 is the umbrella series, not an independent cohort. |

## Recommended analysis sequence

### 1. Reproduce published cell-state claims first

- Download processed count matrices, metadata and TCR/CITE-seq objects where available.
- Reconstruct author-defined cell annotations and compare with independent annotation.
- Confirm batch, donor and tissue compartment structure before pooling.
- Treat donor—not individual cell—as the biological replicate.
- Reproduce the natural-memory/NKR/cytotoxic IEL state relationships in GSE252762.
- Reproduce Tfh-like CD4, B-cell, Treg, CD8 TRM2 and epithelial-state relationships in GSE252545.
- Reproduce NRG1/SMOC2 fibroblast and epithelial progenitor associations in GSE277276.

### 2. Build a cross-study cell-state reference

Use harmonized labels, but retain study-specific annotations:
- gluten-specific/activated CD4, Tfh-like CD4, FOXP3+ Treg, candidate Tr1-like CD4;
- B cells, plasma cells, candidate regulatory B-cell states;
- natural-memory/NKR IEL, cytotoxic IEL, γδ IEL, CD8 TRM;
- mature enterocyte, epithelial progenitor/transit-amplifying cells, goblet/secretory cells;
- myeloid APC subsets, fibroblast/stromal states, endothelial cells.

Do not call a cell Tr1 or Breg based only on a few markers. The public celiac datasets may not directly establish gluten specificity, lineage conversion or suppressive function.

### 3. Test the central hypotheses

**H73 / Tfh-to-Tr1:** Compare celiac Tfh-like CD4 states with the published human Tr1 multiomic reference (GSE261033; Cepika et al. 2026). This is a prioritization exercise only: cross-sectional transcriptomic similarity cannot prove conversion or shared TCR clonotypes. See [human Tr1 reference atlas and celiac comparison](../research/human-tr1-reference-and-celiac-tfh-comparison.md).

**H74 / Tr1-to-Breg network:** Look for spatial co-occurrence of candidate IL-10-associated CD4 states and B-cell states in lymphoid aggregates. Do not label B cells as regulatory without a validated functional signature.

**H75 / functional tolerance without full tissue reset:** Compare treated celiac samples with controls to identify residual tissue changes that persist despite clinical/histological response. These are candidate scars, not automatically pathogenic abnormalities.

**H76 / tissue permissiveness:** Test whether persistent CD8 TRM, epithelial IFN-response and stromal programs correlate across donors. Correlation does not establish that they cause injury on gluten re-exposure.

### 4. Analysis safeguards

- Donor-level pseudobulk or mixed models; avoid cell-level pseudoreplication.
- Explicitly model age, disease state, treatment status, tissue site, sequencing platform and batch where metadata allow.
- Use independent cohorts for validation rather than train/test splits that leak cells from the same donor.
- Keep a record of unavailable modalities: scRNA-seq alone cannot establish peptide specificity, TCR antigen recognition, regulatory suppression or clinical tolerance.
- Distinguish discovery signatures from validated cell identities and causal pathways.

## Initial computational deliverables

1. Dataset manifest with accession, publication, sample counts, modalities, clinical groups, file types and known limitations.
2. Reproducible preprocessing and donor-level quality-control report.
3. Harmonized cell-state reference with confidence and evidence labels.
4. Cross-study replication report for Tfh-like CD4, regulatory candidates, IEL states, epithelial programs and fibroblast states.
5. Prioritized list of experiments that public observational data cannot answer.

## Source links

- GSE252762: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252762
- GSE252545: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252545
- GSE277276: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE277276
- GSE261033: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033 (human Tr1 scMultiome reference)
- GSE333877: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333877 (umbrella/superseries; not an independent cohort)


## Additional antigen-resolved gluten-specific CD4 dataset

- **Jones et al. 2026, Zenodo DOI 10.5281/zenodo.20721145:** processed single-cell gene-expression and paired TCR data plus analysis code for 3,317 gluten-dextramer-positive CD4 cells from four HLA-DQ2.5+ celiac donors. Four immunodominant epitopes, donor hashtag identity and paired TCR alpha-beta are available. This is the highest-priority dataset for scoring the human Tr1 signature in cells with confirmed gluten peptide-HLA specificity.
- **Raw reads:** NCBI SRA BioProject PRJNA1484625.
- **Paper:** https://pmc.ncbi.nlm.nih.gov/articles/PMC13632718/
- **Caveats:** four donors only; one donor contributed most cells; peripheral blood six days after challenge; DQ2.5 only; no functional suppression assay. Donor, not cell, is the biological replicate.
- **Analysis distinction:** this study found little canonical Tfh signature in circulating gluten-specific cells. This does not refute tissue Tfh-like cells in GSE252545; the cohorts sample different compartments.

See [antigen-resolved gluten-specific CD4 states](../research/antigen-resolved-gluten-specific-cd4-states.md) for the full synthesis and proposed comparison with GSE261033.

## 2026-12-07 refinement — Tr1 reference data architecture

The Cepika et al. paper links two official supplementary deliverables from its PMC record: an 8.8 MB PDF and a 239.4 KB ZIP containing Data S1 and S2. The ZIP is the authoritative next target for exact Table S5/Table S12 extraction. The exact gene tables have not yet been extracted, so no classifier implementation should be treated as source-faithful yet.

The paper's data architecture should be tracked by assay rather than treating the 28-sample GSE261033 subseries as the whole reference:
- **GSE261033:** scMultiome-related in-vitro differentiation and selected in-vivo peripheral-blood samples; GEO sample count includes paired modalities and time points, not independent donors.
- **GSE333877:** umbrella/superseries grouping the study's subprojects; do not count it as an independent validation cohort.
- **Additional study components:** the article reports separate bulk RNA-seq and ATAC-seq profiling used to derive the Tr1 regulatory program. The umbrella BioProject record lists separate transcriptome, epigenomics and scMultiome components. Map each subseries and sample before selecting files; do not merge assay-level sample counts into a donor count.

A crucial empirical caution: Cepika et al. labelled their candidate in-vivo single-cell cluster C8 **"Cytotoxic/Tr1"**, not pure Tr1, because it may contain a mixture of Tr1 and cytotoxic/TH1 cells. Within-cluster expression of Tr1-associated markers was heterogeneous. This is a direct precedent for reporting signature-enriched candidate states rather than asserting identity from ScType alone.

Official references:
- Article and supplementary-materials links: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- Data S1/S2 ZIP: https://pmc.ncbi.nlm.nih.gov/articles/instance/13353415/bin/sciadv.aec6358_data_s1_and_s2.zip
- GEO subseries: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033
- GEO umbrella: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333877
- BioProject components: https://www.ncbi.nlm.nih.gov/bioproject/1473142

## Correction: Cepika study has three GEO subseries (2026-12-07)

The prior inventory understated the study's public data architecture by treating GSE261033 as the principal usable reference. The umbrella GSE333877 contains three distinct subseries:
- **GSE261033 — scMultiome:** selected in-vivo peripheral-blood samples plus in-vitro differentiation time points; GEO lists 28 assay samples. These are not 28 independent donors.
- **GSE333876 — ATAC-seq:** 33 samples from the antigen-induced Tr1 and control-cell profiling component. BioProject PRJNA1473148 describes T-allo10 and control T-allo cells generated from total CD4 T-cell/dendritic-cell donor pairs from five healthy donors; Tr1 and non-Tr1 cells were isolated at day 10, with Teff controls from T-allo products.
- **GSE333496 — RNA-seq:** 11 samples, the bulk transcriptomic component used alongside single-cell data to derive the shared Tr1 expression signature.

GSE333877 is the umbrella, not an independent fourth cohort. Do not pool sample counts across modalities or count paired assays as independent donors. The five-donor in-vitro bulk/ATAC component is a more useful independent-donor reference for signature derivation than the very small in-vivo scMultiome cohort, while remaining an alloantigen-driven in-vitro system rather than celiac biology.

This supports a better analysis order: extract and reproduce bulk Tr1-vs-control expression contrasts and ATAC accessibility first; then use scMultiome to understand within-cell heterogeneity and chromatin/RNA concordance; finally test the locked signature in the antigen-resolved Jones celiac dataset.

Sources:
- SuperSeries/BioProject component map: https://www.ncbi.nlm.nih.gov/bioproject/1473142
- ATAC subseries GSE333876 / BioProject PRJNA1473148: https://www.ncbi.nlm.nih.gov/bioproject/1473148
- RNA-seq subseries GSE333496: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333496
- scMultiome GSE261033: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261033
- Umbrella GSE333877: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333877

## Jones et al. Zenodo record: file schema still pending

The Jones et al. article confirms that processed single-cell GEX/TCR data and analysis code are deposited at Zenodo DOI 10.5281/zenodo.20721145, with raw reads at PRJNA1484625. The public article does not enumerate the Zenodo filenames in its data-availability statement. The record's file inventory has not yet been retrieved; inspect the Zenodo API/landing page or run the repository's metadata-first script before selecting a parser or downloading data. Do not assume a Seurat, AnnData, or 10x format until the files are listed.



## Tr1 cytotoxicity refinement

Cepika et al. 2026 report Tr1-associated granzyme B protein and cytotoxic granule release; Tr1 suppression can include killing myeloid APCs. Do not exclude Tr1 identity based on cytotoxic markers alone. In celiac translation, distinguish APC-directed suppressive killing from harmful epithelial injury. The in-vitro Tr1 population also included resting-like and activated subclusters; the activated state had higher LAG3, CTLA4, DUSP4/DUSP5 and JUNB. Bulk ATAC-seq found 881 significantly accessible peaks with AP-1, MAF, IRF and T-box motif enrichment. These are supportive reference features, not proof of durable identity or function. See `research/cepika-human-tr1-mechanistic-refinements.md`. Exact Table S5/S12 gene sets remain unextracted; no classifier or celiac reanalysis is claimed.


## Additional human celiac immune dataset: Passerini et al. 2024

The NLM Dataset Catalog indexes a public supporting-data deposit for Passerini et al. 2024, “IL-10-producing regulatory cells impact on celiac disease evolution” (DOI 10.1016/j.clim.2024.109923). The catalog describes a Mendeley Data / institutional repository deposit (dataset URI `nhzr85fts6`, direct landing page https://ordr.hsr.it/datasets/nhzr85fts6) containing clinical and immunological data used to support the manuscript, plus a `raw_data_description` file mapping raw data to figures/tables.

**Priority:** inspect this deposit before building new analyses. It may allow re-evaluation of the small human potential-CD/active-CD/GFD cohorts, gliadin-specific IFN-gamma/IL-10 responses, DC-10 frequencies and tissue immune composition. First retrieve the data dictionary and file inventory; verify patient-level identifiers, group sizes, missingness, assay definitions and whether raw values are de-identified. Do not infer unreported clinical outcomes or longitudinal trajectories. The cohort is small and the study is observational/ex-vivo, so reanalysis can strengthen estimates and expose confounding but cannot prove DC-10 causality or durable tolerance.

- NLM Dataset Catalog record: https://datasetcatalog.nlm.nih.gov/dataset?q=0001355294
- Dataset landing page: https://ordr.hsr.it/datasets/nhzr85fts6
- Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC10905269/

## Passerini et al. 2024 supporting-data inventory retrieved

The public San Raffaele Open Research Data Repository landing page exposes a complete figure-oriented file inventory under dataset DOI 10.17632/nhzr85fts6.1 (CC BY 4.0). It contains 18 CSV files plus one RTF data dictionary / raw-data description:

- Figure 1A.csv, Figure 1B.csv, Figure 1C.csv, Figure 1D.csv
- Figure 2A.csv, Figure 2B.csv, Figure 2C.csv
- Figure 3A.csv, Figure 3C.csv, Figure 3E.csv
- Figure 4B.csv, Figure 4C.csv
- Figure 5A_5B.csv
- Figure 6A.csv, Figure 6B.csv, Figure 6C.csv, Figure 6D.csv
- Figure 7A.csv, Figure 7B.csv
- Raw data description.rtf

The repository page offers a Download All action and identifies the deposit as CC BY 4.0. The files are organized by manuscript figure rather than as one normalized patient-level table. The RTF data dictionary is essential: inspect it before interpreting columns, denominators, repeated measures, or group labels. The inventory is now verified, but the CSV contents and RTF have not yet been downloaded or analyzed. Next step is to retrieve the archive or individual files, inspect the data dictionary first, then build a figure-to-variable map and check whether participant-level linkage is possible. Do not describe this as a reanalysis until the data are actually processed.

- Dataset DOI: https://doi.org/10.17632/nhzr85fts6.1
- Landing page / file inventory: https://ordr.hsr.it/datasets/nhzr85fts6/1
- Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC10905269/


## Passerini et al. 2024 supporting dataset — file inventory verified

The San Raffaele repository landing page and indexed record identify 18 figure-linked CSV files (Figures 1A–7B, with some panel gaps) plus `Raw data description.rtf`, under CC BY 4.0 (DOI 10.17632/nhzr85fts6.1). The RTF is essential for mapping raw values to figures/tables. The file inventory is documented in `research/passerini-2024-supporting-dataset-inventory.md`. The repository metadata is accessible, but the current retrieval environment did not expose downloadable file bytes; **no raw file has been downloaded or analyzed yet**. Do not claim a reanalysis. Next step is obtain the RTF first, then map units, sample identifiers, cohorts, pairing and missingness before reproducing any figure.
