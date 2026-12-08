# Cepika et al. 2026 — Table S12 extracted Tr1 signature

**Status:** source-extracted and count-verified from the official supplementary workbook.  
**Paper:** Cepika et al., *Science Advances* 2026, DOI [10.1126/sciadv.aec6358](https://doi.org/10.1126/sciadv.aec6358).  
**Source archive:** `sciadv.aec6358_data_s1_and_s2.zip`, uploaded in commit [7433b8b](https://github.com/dkobrenski1/Gluten/commit/7433b8b6cd7a9434bf21c0d37da090f21c7ff31d).  
**Workbook / worksheet:** `aec6358_data_s1.xlsx` / `Table S12`.  
**Archive blob SHA:** `121f26ffccfc4cdb981a04168c4f6ba047985324`.

## Extracted components

| Component | Count | Interpretation |
|---|---:|---|
| Core upregulated genes | 68 | Shared Tr1-up gene set after intersection of scMultiome and published bulk RNA-seq comparisons |
| Core downregulated genes | 13 | Shared Tr1-down gene set from the same cross-platform derivation |
| Added lineage-exclusion genes | 8 | Canonical FOXP3+ Treg, Th17, Tfh and Th2 exclusion markers used to expand the negative classifier |
| Expanded negative set | 21 | 13 core-down plus 8 lineage-exclusion genes; no overlap between these two groups |

The machine-readable source-faithful list is `research/cepika-2026-table-s12-locked-signature.csv`. The order and ranks preserve the order in the corresponding Table S12 columns.

## What Table S12 says about derivation

1. The starting lists are from scMultiome gene-expression comparisons of Tr1 versus other cells, using the thresholds shown in the table.
2. The authors identify common scMultiome Tr1-up and Tr1-down lists (111 and 54 genes, respectively).
3. They intersect those lists with the published bulk Tr1-versus-all RNA-seq comparison, yielding the 68-up / 13-down cross-platform core.
4. Eight lineage-exclusion markers are added to the negative classifier: `RORC`, `IL23R`, `CCR6`, `BCL6`, `CXCR5`, `IKZF2`, `FOXP3`, and `GATA3`.

The 68 upregulated genes are split across two side-by-side columns in Table S12; the 13 downregulated genes and eight added exclusions occupy separate columns. They have been kept as distinct components rather than collapsed into one signed list.

## Important interpretation

The positive set includes inflammatory/activation and cytotoxic-associated genes, including `IFNG`, `IL21`, `CSF2`, `GZMA`, and `CST7`, alongside regulatory-associated genes such as `IL10`, `LAG3`, `CTLA4`, `PDCD1`, `MAF`, `PRDM1`, `HAVCR2`, and `IL2RA`. Therefore:

- Do not use IFN-gamma or granzyme expression as a blanket Tr1 exclusion.
- Do not treat any single positive marker as proof of Tr1 identity or suppressive function.
- Keep the 68-up, 13-down and eight lineage-exclusion components separately scoreable.
- Report activation/interferon and cytotoxic modules separately from the regulatory score.
- Treat a score in Jones et al. gluten-dextramer-positive cells as a candidate Tr1-like program, not functional tolerance or demonstrated lineage conversion.

## Scope and limitations

This extraction verifies the published Table S12 gene membership and direction. It does **not** reproduce the authors' GEO differential-expression analysis, independently validate the thresholds, or establish that this signature is specific to gluten-reactive cells. The Cepika reference was generated in an alloantigen/DC-10 context. The next steps remain donor-aware reproduction in GSE333496, orthogonal chromatin assessment in GSE333876, cell-state inspection in GSE261033, and only then locked scoring in the Jones celiac dataset.

Table S5 is a separate single-cell differential-expression object and must not be substituted for the Table S12 cross-platform signature.
