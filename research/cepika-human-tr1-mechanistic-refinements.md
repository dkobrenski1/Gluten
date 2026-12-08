# Cepika human Tr1 reference: mechanistic and scoring refinements

**Date:** 2026-12-07  
**Evidence status:** primary-paper synthesis; no raw-data reanalysis performed.

## 1. Tr1 suppression can be cytotoxic

Cepika et al. describe human Tr1 cells as capable of expressing IFN-gamma, perforin and granzymes. They note that Tr1-mediated suppression can include killing myeloid antigen-presenting cells (APCs), which reduces the APC support required for effector T-cell activation. In their own antigen-induced human Tr1 system, cells expressed granzyme B protein and released cytotoxic granules after stimulation.

This is not a contradiction in terminology: regulatory function is defined by the net effect on immune responses, not by an absence of effector machinery. But it creates a crucial therapeutic design question for celiac disease: **what is the target of Tr1 cytotoxicity?** Killing an antigen-presenting myeloid cell may be suppressive; damaging enterocytes or other tissue cells would be undesirable. A candidate Tr1 product therefore needs target-resolved functional assays, not merely a suppression assay or cytotoxic-marker panel.

## 2. Tr1 is a heterogeneous, activation-dependent state

The single-cell Tr1 population in the Cepika in-vitro differentiation dataset separated into two related subclusters:
- Tr1-A had higher IL7R and a more resting-memory-like phenotype.
- Tr1-B had higher activation-inducible LAG3, CTLA4, DUSP4 and DUSP5.

The authors' RNA-velocity analysis suggested a resting-to-more-activated direction, but this is computational trajectory inference, not lineage tracing. Only JUNB was differentially expressed between the two subclusters in the reported comparison. This reinforces the need to score resting and activated Tr1-like states separately rather than require every activation marker to be high in every candidate cell.

## 3. Orthogonal chromatin evidence

The bulk ATAC-seq comparison identified 881 significantly accessible peaks in Tr1 cells relative to control populations. Motif/accessibility analyses highlighted AP-1, MAF, IRF and T-box families; IRF4 and BHLHE40 showed prominent footprints. Integration with matched RNA-seq identified Tr1-associated regulatory domains involving genes such as CTLA4, PDCD1, CXCR6, FURIN, MAF, IRF4, BATF and TBX21.

This is a useful orthogonal layer for testing whether a candidate expression program is accompanied by plausible regulatory chromatin. However, accessible motifs and predicted regulatory domains do not by themselves prove stable lineage commitment, antigen specificity or suppressive function.

## 4. Implications for the celiac comparison

The analysis should keep at least five axes separate:

1. **Antigen recognition:** paired TCR and dextramer-defined peptide-HLA specificity.
2. **Regulatory program:** exact published Tr1 positive signature and negative lineage-exclusion signature.
3. **Activation state:** TCR-response/checkpoint and immediate-early programs.
4. **Effector/cytotoxic program:** granzymes, perforin and IFN-gamma-associated features.
5. **Functional target and outcome:** suppression of pathogenic CD4 responses, APC killing, and protection versus injury of epithelial targets.

Do not subtract all cytotoxic expression from a Tr1 score: that would erase a documented feature of bona fide human Tr1 cells. Instead, report cytotoxic modules separately and test their relationship to regulatory signatures. In functional follow-up, distinguish APC-directed cytotoxic suppression from epithelial cytotoxicity.

## 5. Exact supplementary gene sets remain a hard gate

The article's Table S12 is the source of the 68 shared up-regulated and 13 shared down-regulated genes; the expanded ScType classifier adds eight lineage-exclusion markers. Table S5 contains the separate 90-gene initial single-cell up-regulated set. The official Data S1/S2 ZIP is linked from the PMC article (239.4 KB), but its contents were not successfully retrieved in this session. Therefore:
- no exact gene symbols are transcribed here;
- no overlaps among the 13 negative genes and eight additional markers are asserted;
- no source-faithful classifier or score has been implemented.

## 6. Immediate experimental priorities

1. Establish whether candidate Tr1-like gluten-specific cells suppress cognate gluten-reactive CD4 cells after a rest/withdrawal period.
2. Determine whether suppression is IL-10/checkpoint dependent, APC-contact dependent, or partly mediated by APC killing.
3. Test APC killing and epithelial injury as separate outcomes using relevant human target cells or organoid systems.
4. Evaluate stability after inflammatory challenge, including IL-15/IL-21-rich conditions, without assuming those conditions necessarily destabilize every Tr1 product.
5. Track the same antigen-specific clonotypes over time to distinguish conversion from selective expansion of pre-existing regulatory clones.

## Sources

- Cepika et al. 2026, *Science Advances*, DOI: 10.1126/sciadv.aec6358; PMCID: PMC13353415. https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- Official supplementary files, including Data S1/S2 ZIP: https://pmc.ncbi.nlm.nih.gov/articles/instance/13353415/bin/sciadv.aec6358_data_s1_and_s2.zip
- Bulk ATAC-seq: GSE333876; BioProject PRJNA1473148.
- Bulk RNA-seq: GSE333496; BioProject PRJNA1471185.
- scMultiome: GSE261033.
