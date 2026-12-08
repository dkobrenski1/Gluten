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

## Supplement files located and an important annotation warning (2026-12-07)

The primary article's PMC supplementary-materials section explicitly links both the 8.8 MB PDF and a separate 239.4 KB ZIP named `sciadv.aec6358_data_s1_and_s2.zip`. The latter is the next authoritative extraction target for Data S1/S2; the exact Table S5/Table S12 rows have **not yet been extracted or independently checked**. Preserve this distinction: locating the official file is not the same as extracting or verifying its contents.

A further caution comes directly from the paper's own in-vivo analysis. The authors did **not** confidently label their candidate cluster C8 as pure Tr1: they annotated it **"Cytotoxic/Tr1"**, explicitly noting that it could contain a mixture of Tr1 and cytotoxic or TH1 cells. Within that cluster, some cells had high LAG3/CXCR6/CD38 while others showed only background expression. This is a particularly relevant warning for our celiac comparison, where gluten-specific CD4 cells are predominantly activated/Th1-like and include a cytotoxic subset. A positive ScType score should therefore be reported as a Tr1-signature-enriched candidate state, not a definitive Tr1 cell identity.

The paper also shows why one cannot demand a fixed level of every canonical marker: in its candidate C8 cluster, CTLA4 was lower than in FOXP3+ Tregs, and CXCR6 was also expressed in Th17 and Treg clusters. IFNG, GZMA and GZMB were present in the candidate cluster, while MAF was also expressed in effector clusters. These findings reinforce the plan to retain separate positive, negative-lineage, activation, cytokine and cytotoxic modules and to examine per-cell heterogeneity.

### Updated extraction workflow

1. Obtain the official Data S1/S2 ZIP and inspect its file inventory without changing or reformatting source tables.
2. Identify the exact table(s) containing Table S5 and Table S12 and preserve the original worksheets/columns.
3. Export source-attributed machine-readable TSV/CSV copies with table number, direction, comparison, and source filename recorded.
4. Verify counts (90 initial single-cell upregulated; 68 upregulated + 13 downregulated cross-platform core) against the article text and supplement.
5. Compare the eight added lineage-exclusion genes with the 13 core downregulated genes; calculate the actual unique expanded negative-set size rather than assuming no overlap.
6. Only then implement a source-faithful ScType matrix and a separately labelled project sensitivity-analysis score.

### Additional primary-source links

- Official supplement landing section in PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/#supplementary-materials
- Data S1/S2 ZIP: https://pmc.ncbi.nlm.nih.gov/articles/instance/13353415/bin/sciadv.aec6358_data_s1_and_s2.zip
- Article text describing the ambiguous in-vivo cluster and signature: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/
- Related GEO umbrella record: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333877

## Refined use of the full Cepika GEO study (2026-12-07)

The reference is not limited to the GSE261033 scMultiome subseries. Its umbrella GSE333877 contains:
- GSE333496 bulk RNA-seq (11 samples), used as part of the cross-platform signature derivation;
- GSE333876 bulk ATAC-seq (33 samples), including Tr1/non-Tr1/Teff comparisons from in-vitro T-allo10/T-allo products generated across five healthy donor pairs;
- GSE261033 scMultiome (28 assay samples), including in-vivo samples and in-vitro differentiation time points.

The five-donor bulk RNA/ATAC comparisons should be the first reference layer for donor-aware reproduction of the Tr1 program. The small in-vivo multiome samples should be treated as a separate external-context demonstration, not as the source of population-level reference distributions. The umbrella GSE333877 is not an independent cohort.

Recommended order:
1. Obtain exact official Table S5/Table S12 gene lists from the article's Data S1/S2 supplement.
2. Reproduce the bulk RNA differential-expression direction and donor structure in GSE333496.
3. Assess whether positive signature genes and relevant regulatory loci show coherent ATAC accessibility in GSE333876.
4. Use GSE261033 to assess cell-level heterogeneity, RNA/ATAC concordance and candidate Tr1-like states.
5. Lock scoring rules before evaluating the Jones antigen-resolved celiac dataset.

ATAC accessibility is supportive regulatory-context evidence, not proof of gene expression, lineage stability or suppressive function. Donors—not cells, libraries or assay modalities—remain the biological units.



## Additional mechanistic constraint — Tr1 cytotoxicity and activation-state heterogeneity

Cepika et al. 2026 report that human antigen-induced Tr1 cells can express IFN-gamma, perforin and granzymes; their suppressive mechanism can include killing myeloid APCs. In the study's in-vitro system, Tr1 cells expressed granzyme B protein and released cytotoxic granules after stimulation. Cytotoxic expression must not be treated as an automatic exclusion from Tr1 identity. The therapeutic question is target-resolved: APC killing may suppress antigen presentation, while epithelial-cell injury would be harmful. The celiac analysis must report cytotoxicity separately from regulatory scoring and must not erase it from the Tr1 signature.

The in-vitro Tr1 population also separated into resting-like Tr1-A and more activated Tr1-B states. Tr1-B had higher activation-inducible LAG3, CTLA4, DUSP4/DUSP5 and JUNB; RNA-velocity suggested a resting-to-activated direction but did not establish lineage conversion. Candidate regulatory states may be resting or activated, so marker thresholds must account for state.

Orthogonal chromatin evidence is available: 881 significantly accessible peaks in Tr1 versus control populations, with AP-1, MAF, IRF and T-box motif enrichment and prominent IRF4/BHLHE40 footprints. Use chromatin concordance as supporting evidence, not proof of stable lineage or function.

Functional validation priorities now explicitly separate (a) suppression of gluten-reactive CD4 cells, (b) APC-directed cytotoxicity, and (c) epithelial injury. A Tr1-like product should not be considered therapeutically suitable without demonstrating the desired target/outcome profile.

## Functional regulator modules — do not collapse into one master-regulator score

Human CRISPR perturbation data from Cepika et al. 2026 indicate distinct roles: IRF4 knockout reduced Tr1 frequency, LAG3/CTLA-4 and responder-T-cell suppression (with reduced overall culture expansion); BATF knockout reduced granzyme B but did not significantly reduce Tr1 differentiation; MAF knockout reduced IL-10 but did not significantly alter Tr1 frequency or the suppression assay used. Transient MAF CRISPRa increased IL-10 and Tr1 yield in vitro. These findings come from an alloantigen/DC-10 culture model, not gluten-specific celiac cells.

BHLHE40 illustrates why expression is not necessity: despite enrichment in Tr1 profiles, earlier human experiments found BHLHE40 can repress IL-10 and increase IFN-gamma, and is dispensable for in-vitro Tr1 differentiation. Overexpression could induce CD49b/LAG3 while promoting IFN-gamma. Therefore keep separate candidate modules for IRF4-associated differentiation/fitness and checkpoint phenotype, BATF-associated cytotoxic/activation features, MAF/IL-10 output, and BHLHE40-associated cytokine balance. Do not treat TF mRNA abundance as a direct measure of TF activity, necessity or durable function.

See human-tr1-functional-regulator-division-of-labor.md.

## Durability evidence and endpoint separation

Human alloantigen-specific T-allo10 Tr1-enriched products have persistence evidence: Cepika et al. 2026 analyzed patient CD4 cells at days 35, 90 and 300 after T-allo10 infusion plus allo-HSCT. ATAC motif-based digital cytometry correlated with flow cytometry and supported earlier TCR-clonotype tracking up to 300 days. A separate nine-month single-cell sample from one treated patient contained a Tr1-signature-enriched cluster. This is evidence of cell/molecular persistence in a transplant setting, not proof of durable functional celiac tolerance. The single-cell cluster was labelled Cytotoxic/Tr1 because it may include conventional cytotoxic/Th1 cells.

Keep four endpoints distinct: (1) transferred-cell/clonotype persistence, (2) persistence of a Tr1-associated molecular/chromatin program, (3) persistent suppressive function, and (4) durable host tolerance after intervention/supporting conditions are withdrawn. Current human data support the first two more directly than the latter two.

Cepika et al. also note that ex-vivo circulating Tr1 cells express lower levels of many TCR-inducible cytokines, chemokines and coinhibitory molecules than in-vitro-induced Tr1 cells; CTLA-4 is relatively higher than in non-Tr1 memory CD4 cells but lower than in strongly activated in-vitro Tr1 cells. Score broad lineage programs separately from activation state; low inducible-marker expression in a resting cell is not sufficient to exclude regulatory memory.

See human-tr1-persistence-and-durability-evidence.md.

## Maintenance mechanism: IL-10R feedback is a separate axis from Tr1 induction

Brockmann et al. 2017 (PMID 28003377; PMCID PMC5263184) found that IL-10R signaling was not required for initial acquisition of a Tr1-like phenotype in mouse experiments, but was required for sustained IL-10 production and full in-vivo suppressive function. IL-10R-impaired Tr1 cells initially resembled controls, but after transfer only ~10% retained IL-10 expression at five weeks versus ~45% of wild-type cells. IL-10R/p38 signaling sustained IL-10 production; p38 inhibition reduced IL-10-positive Tr1 cells. Blocking IL-10R also reduced IL-10 production in mature human Tr1 cells in vitro, but long-term disease-control evidence was in mice.

This supports separate measurements of induction, persistence, IL-10R signaling, IL-10 output and suppressive function. A self-reinforcing IL-10 loop may maintain Tr1 function, but it is not proof of autonomous epigenetic memory and has not been tested in celiac-specific Tr1 cells.

Celiac-specific evidence provides a bridge but not the missing mechanism: Gianfrani et al. 2006 isolated DQ2-restricted gliadin-specific Tr1 clones from treated celiac intestinal mucosa that suppressed pathogenic Th0 clones in vitro. Salvati et al. 2005 found IL-10 induced long-term hyporesponsiveness in gliadin-specific mucosal T-cell lines ex vivo. Neither establishes durable in-vivo Tr1 conversion or IL-10R-dependent maintenance.

A 2024 mouse TFH-to-Tr1 study found Tr1-associated loci including Il10 were epigenetically poised in TFH precursors, suggesting chromatin competence can precede conversion. This is mouse mechanistic evidence, not proof in human celiac memory cells.

Keep chromatin competence, IL-10R feedback, antigen/TCR triggering and tissue inflammatory context as separate but potentially interacting layers. See human-tr1-il10r-feedback-and-maintenance.md.


## GEO accession audit and corrected dataset map (2026-12-08)

A closer accession-level check resolves an ambiguity in the public records. The paper's data-availability statement explicitly names **GSE261033**, which is the scMultiome subseries (28 assay samples). NCBI also exposes the umbrella/superseries **GSE333877**, which groups three assay subseries:

- **GSE333496** — bulk RNA-seq (11 samples; Tr1, non-Tr1 and comparator populations).
- **GSE333876** — bulk ATAC-seq (33 samples; Tr1/control/effector material, generated across five healthy donor pairs).
- **GSE261033** — scMultiome (28 assay samples; in-vitro differentiation time points plus selected healthy-donor and post-treatment patient samples).

The umbrella record is associated with BioProject **PRJNA1473142**; the three subprojects include PRJNA1471185 (RNA-seq), PRJNA1473148 (ATAC-seq), and PRJNA1084855 (scMultiome). NCBI reports approximately 8.466 GB of GEO supplementary files for the umbrella project. This is a different measure from raw SRA read volume and should not be described as the size of one processed matrix.

This distinction matters for provenance: the article's cited GSE261033 accession is not the whole study. For a source-faithful signature audit, use the umbrella and its subseries, but keep the assay types and biological donors separate. In particular, 11/33/28 are assay-sample counts, not independent donor counts; paired libraries and time points must not inflate biological n.

The paper text confirms that Table S12 contains 68 common upregulated and 13 common downregulated genes, and that the expanded negative classifier additionally includes FOXP3, IKZF2, RORC, IL23R, CCR6, BCL6, CXCR5 and GATA3. The exact table rows remain unavailable to this project until the official supplement is successfully downloaded and parsed. The official PMC page links an 8.8 MB supplementary PDF and a 239.4 KB Data S1/S2 ZIP; browser retrieval currently encounters an access challenge. No exact gene membership, GEO matrix download or reanalysis is claimed.

**Updated access priority:** obtain the compact processed GSE333496/GSE333876 files first (or their series matrices), then inspect the smaller selected GSE261033 cell-level files. Avoid downloading raw FASTQ/SRA data unless processed files prove inadequate.


## Independent human Tr1 reference for signature stress-testing (2026-12-08)

A useful independent GEO reference is **GSE169761**, “Gene expression of type 1 regulatory T (Tr1) cells” (Uyeda et al.; PMID 34305917). It contains bulk RNA-seq from ex-vivo sorted peripheral-blood CD4 memory cells from three healthy donors: CD49b+LAG3+ Tr1 cells versus CD49b−LAG3− non-Tr1 memory cells. This dataset is distinct from Cepika et al.'s alloantigen-induced T-allo10 model and offers a small external test of whether candidate signature components generalize to ex-vivo human Tr1 cells.

It is not a perfect gold standard: the cells were operationally defined partly by the CD49b/LAG3 phenotype, the cohort is only three healthy donors, and the contrast is not antigen-specific celiac tissue. Use it as a **secondary, independent reference**, not to train or tune the Cepika-derived signature. A robust analysis should report which genes/modules reproduce in GSE169761, which are specific to the alloantigen-induced culture context, and whether the positive/negative signature balance survives.

Recommended reference hierarchy now:
1. Cepika GSE333496 bulk RNA-seq — primary source for reproducing the published cross-platform expression signature.
2. Cepika GSE333876 bulk ATAC-seq — orthogonal chromatin support, with donor-paired contrasts.
3. Cepika GSE261033 scMultiome — cell-state heterogeneity and RNA/ATAC concordance, with small in-vivo n.
4. Uyeda GSE169761 — independent ex-vivo human Tr1 generalization check.
5. Jones et al. 2026 — target celiac dataset, analyzed only after the signature and scoring rules are locked.

The GSE333876 sample metadata identify five donor-matched Tr1, DN, Teff and parental CD4 groups, plus a separate longitudinal post-treatment cohort and healthy controls. The primary in-vitro contrast should therefore be paired by donor wherever the sample metadata support it. Do not treat the 33 ATAC libraries as 33 independent people.

## Official Table S12 extraction completed (2026-12-08)

The official supplement archive is now in the repository root: `sciadv.aec6358_data_s1_and_s2.zip`. I extracted `aec6358_data_s1.xlsx`, worksheet **Table S12**, and stored the exact gene membership/directions in `research/cepika-2026-table-s12-locked-signature.csv`. The accompanying extraction note is `research/cepika-2026-table-s12-extraction.md`.

Verified source counts:
- 68 core Tr1-upregulated genes.
- 13 core Tr1-downregulated genes.
- 8 added lineage-exclusion genes.
- 21 unique genes in the expanded negative set; no overlap between the 13 and the 8.

The Table S12 derivation is a cross-platform intersection: scMultiome Tr1-versus-other gene lists are intersected with the published bulk Tr1-versus-all RNA-seq comparison. This is the source-defined core signature. Keep its three components separate. The positive set includes `IFNG`, `IL21`, `CSF2`, `GZMA` and `CST7`; cytotoxic/interferon activity is therefore not a blanket exclusion. Score those programs separately and do not infer suppression from RNA expression.

This update supersedes the earlier statements in this document that exact Table S12 rows had not been extracted. It does not mean the GEO contrasts have been independently reproduced, and it does not complete Table S5 extraction or Jones-data scoring. Table S5 (single-cell DEG object) and Table S12 (cross-platform core signature) must remain distinct.

## Independent ex-vivo validation dataset added: GSE169761 (2026-12-08)

GEO metadata confirm GSE169761 contains 11 RNA-seq libraries from three healthy donors, with ex-vivo sorted CD49b+LAG3+ Tr1 and CD49b−LAG3− non-Tr1 memory CD4 cells. A processed counts file (`GSE169761_all_stats_and_counts.txt.gz`, 320.2 KB) is available. This is an independent context check for the locked Table S12 signature, not a gold standard: the cohort is small, the cell identity is marker-defined, and resting ex-vivo Tr1 cells may have lower TCR-inducible gene expression than activated DC-10-induced Tr1 cells. Analyze paired within-donor differences and report per-donor consistency; do not treat 11 libraries as independent donors. The file has not yet been downloaded or analyzed. Full plan: `research/independent-human-tr1-reference-GSE169761.md`.

GSE333496 sample metadata show 11 libraries across three donors (3 Tr1, 3 DN, 3 parental CD4, 2 Teff); GSE333876 contains 33 ATAC libraries including five donor-matched in-vitro groups plus distinct longitudinal post-infusion patient samples and healthy controls. Keep the induced in-vitro contrasts separate from longitudinal samples and use donor-aware comparisons.
