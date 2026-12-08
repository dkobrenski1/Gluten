# Reproducible celiac single-cell analysis

This folder contains reproducible analysis utilities. No raw or processed data are committed here; use the source repositories and preserve their original metadata and checksums.

## Priority experiment

Compare the human Tr1 reference from Cepika et al. 2026 (GSE261033) with the antigen-resolved gluten-specific CD4 cells from Jones et al. 2026 (Zenodo DOI 10.5281/zenodo.20721145).

The Jones dataset is especially useful because every analyzed CD4 cell was assigned gluten peptide-HLA dextramer specificity, paired TCRαβ and donor identity. The Tr1 reference provides an independent multiomic molecular signature. This comparison can identify candidate Tr1-like programs among confirmed gluten-reactive cells, but cannot prove suppressive function or lineage conversion.

## Cepika human Tr1 reference: use the three assay layers in order

The Tr1 reference is a GEO umbrella project, not one homogeneous cohort:
- **GSE333496:** bulk RNA-seq, 11 assay samples; use this donor-paired in-vitro Tr1/control component to reproduce the expression contrasts and derive the source signature.
- **GSE333876:** bulk ATAC-seq, 33 assay samples; use as an orthogonal regulatory layer. The associated BioProject describes T-allo10 and control T-allo populations from five healthy donor pairs.
- **GSE261033:** scMultiome, 28 assay samples; use to examine cell-state heterogeneity and RNA/chromatin concordance, not as 28 independent donors.
- **GSE333877:** umbrella/superseries only; do not count it as an additional cohort.

Recommended order: (1) reproduce bulk RNA differential expression with donor-aware contrasts; (2) examine matched ATAC accessibility and motif evidence; (3) inspect single-cell heterogeneity; (4) lock the exact published gene sets; (5) score the Jones gluten-dextramer-positive cells. The Tr1 cells were induced in an alloantigen/DC-10 setting, so even a well-reproduced signature is a reference program, not proof that gluten-specific celiac cells can become suppressive Tr1 cells.

The official Cepika supplement is linked from the article: PDF and Data S1/S2 ZIP. Exact Table S5/Table S12 gene lists have not yet been extracted; keep classifier implementation blocked until those lists, directions and overlaps are verified.

## Step 1: inspect the Zenodo deposit

From the repository root:

```bash
python -m pip install -r analysis/requirements.txt
python analysis/inspect_zenodo_record.py --metadata data/metadata/jones_zenodo_record.json
```

This is metadata-only by default. Review the file inventory and sizes before downloading anything.

To download a selected file, copy its exact key from the inventory:

```bash
python analysis/inspect_zenodo_record.py --download --file "EXACT_FILE_KEY"
```

To download all files, omit `--file`. Some files may be large. Downloads are stored under `data/raw/jones_2026/` by default.

## Step 2: inspect before parsing

Do not assume a particular matrix format. After retrieving the manifest:
- identify whether counts are raw or normalized;
- locate cell metadata, donor labels, epitope/dextramer labels, TCR clonotypes and cluster labels;
- identify the authors' original code and reproduce their filtering/annotation first;
- record package versions and exact file checksums;
- retain all four donor identities and avoid treating cells as independent replicates.

## Step 3: planned Tr1 signature comparison

The planned comparison should:
1. use the published Cepika Tr1 signature rather than a hand-picked marker panel;
2. compare candidate Tr1 scores with matched activated Th1-like, classical FOXP3+ Treg and cytotoxic CD4 populations;
3. report regulatory, activation/checkpoint, interferon and cytotoxic modules separately;
4. perform sensitivity analysis after excluding generic activation and interferon-response genes;
5. summarize results at donor level and show each donor separately;
6. avoid calling any cell Tr1 without functional evidence.

## Guardrails

- Never infer gluten specificity from a transcriptional signature; use the dextramer annotations.
- Never infer suppressive function from FOXP3, IL10 or checkpoint expression alone.
- Do not infer Tfh-to-Tr1 lineage conversion from cross-sectional transcriptomes.
- Do not pool unrelated studies as if they were matched donors.
- No patient gluten exposure or self-experimentation is part of this research workflow.


## Signature interpretation and dataset caveats

The Cepika signature is defined by 68 commonly up-regulated and 13 commonly down-regulated genes shared between single-cell and prior bulk RNA-seq comparisons (Table S12). The authors expand the negative list with eight canonical lineage-exclusion markers (FOXP3, IKZF2, RORC, IL23R, CCR6, BCL6, CXCR5, GATA3). Keep the positive signature, core down-regulated genes and added lineage-exclusion genes as separate score components. Exact gene membership and overlap must be extracted from the official supplement before implementing the published classifier.

GSE261033's 28 samples combine in-vitro differentiation time points from two donors, two healthy-donor blood samples, and one patient sampled nine months after T-allo10 infusion plus allo-HSCT. The patient observation cannot isolate Tr1 persistence from transplantation, disease and treatment context. The authors explicitly annotate a candidate cluster Cytotoxic/Tr1 because it may mix Tr1 with cytotoxic/Th1 cells. Treat it as a candidate phenotype, not definitive ground truth.

Functional perturbation supports modular rather than single-switch Tr1 biology: IRF4 KO reduced Tr1 frequency/phenotype and suppression (with reduced overall expansion); BATF KO reduced granzyme B without significantly reducing Tr1 differentiation; MAF KO reduced IL-10 but did not significantly change measured suppression; transient MAF CRISPRa increased IL-10 and Tr1 yield. This motivates separate regulatory, lineage-exclusion, activation/inflammation and cytotoxic modules in the celiac analysis.

## Locked published Tr1 signature — Table S12 extracted

The official Cepika Data S1/S2 archive is now committed at the repository root. Table S12 has been extracted from `aec6358_data_s1.xlsx` and stored as `research/cepika-2026-table-s12-locked-signature.csv` (68 core up, 13 core down, eight added lineage-exclusion genes). The expanded negative set contains 21 unique genes; the two negative components do not overlap. See `research/cepika-2026-table-s12-extraction.md` for source provenance, derivation and interpretation.

This resolves the previous exact-gene-list blocker for Table S12. It does not resolve the separate Table S5 extraction, independent GEO reproduction, or Jones data schema/download. Keep Table S12's positive, core-down and lineage-exclusion components separate in scoring. Because the positive set includes `IFNG`, `IL21`, `CSF2` and `GZMA`, inflammatory/cytotoxic expression must be reported as a distinct module rather than treated as a binary exclusion.

## Independent ex-vivo human Tr1 reference: GSE169761

GSE169761 (Uyeda et al., PMID 34305917) contains processed RNA-seq counts for ex-vivo sorted human Tr1 (CD49b+LAG3+) and non-Tr1 memory CD4 cells from three healthy donors. GEO lists 11 libraries and a 320.2 KB processed counts file. This is a useful independent context check against the Cepika-derived Table S12 signature, but it is small and the Tr1 reference is phenotype-defined; it is not a gold standard or a celiac model. See `research/independent-human-tr1-reference-GSE169761.md` for the donor-aware analysis plan. Do not treat 11 libraries as 11 independent donors.

The Cepika bulk RNA-seq GSE333496 also has 11 libraries across three donors (Tr1, DN, parental CD4, and two Teff libraries); use donor-aware contrasts and inspect the sample metadata rather than assuming balanced replication. GSE333876 has 33 ATAC libraries, including five donor-matched in-vitro groups plus separate longitudinal post-infusion samples and healthy controls. Analyze those designs separately.
