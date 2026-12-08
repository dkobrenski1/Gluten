# Independent ex-vivo human Tr1 reference: GSE169761

**Status:** accession and sample design verified; processed counts identified; no files downloaded or analyzed yet.  
**GEO:** [GSE169761](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE169761)  
**Paper:** Uyeda et al., PMID 34305917 (2021).  
**BioProject / SRA:** PRJNA717814 / SRP312385.

## What the dataset contains

GSE169761 is RNA-seq from ex-vivo sorted human peripheral-blood memory CD4 cells from three healthy donors. The Tr1 gate was CD3+/CD4+/CD45RA−/LAG3+/CD49b+; the comparator was CD3+/CD4+/CD45RA−/LAG3−/CD49b− non-Tr1 memory CD4 cells. GEO lists 11 samples and a processed supplementary file, `GSE169761_all_stats_and_counts.txt.gz` (320.2 KB), described as containing raw counts for each sample.

The listed sample design is donor-paired, with two DN libraries for each donor and Tr1 libraries for donors 2857 and 5168 (two each) and donor 2858 (one listed). These are libraries from three donors, not 11 independent biological replicates. Model donor as the biological unit; preserve pairing and avoid pseudoreplication.

## Why this is valuable for the Cepika signature

This is a useful independent human reference because the cells were isolated ex vivo rather than induced in vitro with alloantigen/DC-10. It can test whether the locked Cepika Table S12 program retains signal in a distinct human Tr1 preparation and whether the program is robust to activation-state differences.

It is not a definitive gold standard:
- Only three healthy donors.
- Tr1 identity was operationally defined by LAG3/CD49b sorting, so the reference is not independent of those markers.
- Ex-vivo circulating Tr1 cells may be relatively resting and express lower levels of TCR-inducible cytokines, chemokines and coinhibitory genes than activated in-vitro Tr1 cells. A weaker score may therefore reflect activation context rather than absence of Tr1 biology.
- It does not model gluten specificity, celiac disease, intestinal tissue or suppressive function in vivo.

## Recommended analysis

1. Download and archive the processed counts file, retaining the original GEO metadata and checksum.
2. Map gene identifiers to the exact gene-symbol convention in the locked Table S12 CSV; document unmapped and duplicated symbols.
3. Use paired donor-level comparisons (Tr1 vs DN) and donor-aware effect estimates. Do not treat technical/library replicates as independent donors.
4. Score the 68-gene up module, 13-gene core-down module and eight lineage-exclusion genes separately. Keep the expanded negative score transparent rather than folding all 21 into a single opaque value.
5. Compare the Cepika score with the dataset's own Tr1-vs-DN differential expression. Report per-donor direction and consistency, not only a pooled p-value.
6. Repeat with activation-sensitive genes reported separately (for example IFNG, IL21, CSF2, GZMA) so that a low resting-state cytokine signal does not dominate interpretation.
7. Treat this as cross-context support, not proof of Tr1 function or lineage stability.

## Relationship to the Cepika reference datasets

- **GSE333496 bulk RNA-seq:** 11 libraries across three donor-matched in-vitro groups (Tr1, DN, parental CD4; plus Teff with only two libraries listed). This is the primary dataset for reproducing the source's induced-Tr1 contrast.
- **GSE333876 ATAC-seq:** 33 libraries, including five donor-matched in-vitro groups (Tr1, DN, Teff, parental CD4) and separate longitudinal post-infusion patient samples and healthy controls. Analyze the in-vitro donor-matched contrast separately from the longitudinal samples.
- **GSE261033 scMultiome:** longitudinal/differentiation and in-vivo samples; useful for cell-state heterogeneity and chromatin corroboration, but larger and more complex.
- **GSE169761:** independent ex-vivo sorted reference; small, but important as an external context check.

## Current status

Accession, sample design and processed-file availability have been verified from GEO. No expression values have been downloaded, scored or reanalyzed yet. The next data-processing milestone is to obtain the 320.2 KB counts file and run a small, reproducible paired-donor validation of the locked Table S12 signature.
