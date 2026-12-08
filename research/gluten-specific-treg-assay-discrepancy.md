# Gluten-specific regulatory T-cell estimates: why two human studies report different proportions

**Status:** Evidence synthesis; no new data analysis performed  
**Core question:** Why did Cook et al. (2017) report that roughly 80% of circulating gluten-responsive CD4 T cells were FOXP3+CD39+ regulatory T cells, whereas Jones et al. (2026) identified a much smaller classical FOXP3+ Treg-like cluster (~2%) among dextramer-sorted gluten-specific CD4 T cells?

## Short answer

These results should be treated as a real, unresolved cross-study discrepancy—not averaged, and not resolved by assuming one study is wrong. The studies used materially different ways to define the denominator and identify antigen-responsive cells:

- **Cook et al. 2017** used an activation-induced OX40 assay. After a 44-hour peptide stimulation, CD4 cells co-expressing CD25 and OX40 were treated as antigen-responsive; CD39 further identified a population highly enriched for memory FOXP3+ Tregs. The authors reported that about 80% of the ex-vivo circulating gluten-specific CD4 response after wheat challenge was FOXP3+CD39+. They also reported that the isolated gluten-specific FOXP3+CD39+ cells had reduced suppressive function after short in-vitro expansion compared with polyclonal Tregs.
- **Jones et al. 2026** used DNA-barcoded HLA-DQ2.5-gluten dextramers to directly sort peptide-MHC-binding CD4 cells six days after wheat challenge, then performed single-cell RNA/TCR profiling. They identified a small cluster (~2% overall) with a classical FOXP3+CD25-high/IL2RA-high, CD127-low/IL7R-low Treg transcriptional phenotype. It was detected across three donors, with a maximum relative frequency of 6.9% in one donor. The study did not functionally test suppression by these cells.

The two measurements are not identical biological quantities. OX40 activation-induced capture and direct pMHC-dextramer binding impose different selection gates, and their denominators need not contain the same mixture of conventional effector cells, regulatory cells, and cells that respond differently to in-vitro stimulation. Both studies sampled after challenge, around the period when gluten-reactive cells recirculate, so timing alone is not an adequate explanation.

## What is established

### Cook et al. 2017

- Treated celiac patients underwent oral wheat challenge; circulating responses peaked around day 6.
- Antigen-responsive cells were identified by induced CD25/OX40 co-expression after peptide stimulation, not by direct tetramer binding or cytokine production.
- The CD25+OX40+CD39+ fraction was strongly enriched for cells with a memory Treg phenotype (CD25-high, CD127-low, FOXP3+).
- FOXP3 Treg-specific demethylated-region measurements supported a Treg-lineage origin for the examined CD39+ population, although sample sizes for methylation were small.
- Gluten-specific FOXP3+CD39+ cells showed reduced suppressive activity after short in-vitro expansion relative to polyclonal Tregs. This is evidence of impaired function in that assay context, not proof that every such cell is nonfunctional in vivo.

### Jones et al. 2026

- 3,317 dextramer-positive gluten-specific CD4 cells were profiled from four HLA-DQ2.5-positive celiac donors, six days after wheat challenge; one donor contributed most cells.
- The majority showed activated effector-memory Th1-like states. A small classical FOXP3+ Treg-like cluster and a separate cytotoxic CD4 state were identified.
- The Treg-like cluster appeared across three donors; its highest donor-level relative frequency was 6.9%.
- The study explicitly notes the contrast with Cook et al. and suggests the difference may relate to the direct dextramer-based approach and the phenotype it captures.
- No suppressive assay established that the Jones cluster was functionally regulatory. Transcriptomic identity is a candidate label, not a potency measurement.

## Interpretations that should remain separate

1. **Conventional FOXP3+ Tregs are not Tr1 cells.** The Jones cluster is described as classical FOXP3+ Treg-like. It must not be counted as a Tr1 population or used as a substitute for the Cepika human Tr1 signature.
2. **Antigen recognition is not suppressive function.** Dextramer binding identifies TCR recognition of a peptide-HLA complex; it does not establish that a cell suppresses other cells.
3. **FOXP3/CD39 phenotype is not sufficient to infer intact potency.** Cook et al. directly reported reduced suppressive function after expansion, despite a strong Treg phenotype.
4. **A low frequency in one assay does not prove regulatory cells are rare in all compartments.** Circulating blood after challenge is a narrow time- and compartment-specific sample; mucosal regulatory cells may differ.
5. **Neither study establishes durable tolerance.** Both are short post-challenge observations. Neither demonstrates sustained mucosal protection after withdrawal of a tolerizing intervention.

## Most plausible sources of the discrepancy to test

| Potential source | Why it matters | Evidence needed |
|---|---|---|
| Assay-defined denominator | OX40 activation-induced capture and direct dextramer sorting select overlapping but non-identical populations | Apply both assays to matched samples and compare cell identities |
| Antigen/epitope coverage | Peptide pools and defined DQ2.5 dextramers may capture different fractions of the response | Matched epitope panels, peptide pools, and HLA genotype |
| Cell-state-dependent assay sensitivity | Tregs and effectors may differ in activation-marker induction, TCR avidity, or recovery | Spike-in/recovery controls and paired flow/single-cell assays |
| Donor and cohort effects | Jones included only four donors, with one donor dominating cell counts | Larger donor-level replication; analyze donors as biological units |
| Tissue compartment | Blood is not a census of intestinal regulatory populations | Paired blood and duodenal sampling |
| Functional definition | Neither marker set alone guarantees suppression; Cook's expansion assay may also alter state | Freshly isolated, antigen-specific suppression assays with lineage and viability controls |

These are hypotheses, not demonstrated explanations. The two studies' reported percentages should not be directly compared as if they came from the same assay and denominator.

## Consequences for the project’s Tr1 analysis

- Keep **conventional FOXP3+ Treg**, **Tr1-like regulatory**, **activated Th1/effector**, and **cytotoxic CD4** as distinct candidate states.
- Do not use FOXP3, CD39, CTLA4, TIGIT, or IL2RA alone as a Tr1 classifier.
- Preserve separate outputs for phenotype/signature score, lineage support, activation/inflammation, cytotoxic machinery, and functional suppression.
- The Cepika Tr1 reference should be validated against its own published source lists and independent ex-vivo Tr1 data; the Jones dataset is a celiac target dataset, not a training set for defining Tr1.
- If the Jones processed data are analyzed, use donor-aware summaries and report the imbalance in cell contributions. Cell counts must not be treated as independent biological replicates.

## Priority experiment

In a matched post-challenge sample, run the OX40 activation-induced assay and DQ2.5-gluten dextramer staining in parallel, then profile both captured populations with the same single-cell RNA/protein/TCR panel. Sort candidate conventional Tregs and candidate Tr1-like cells separately for immediate functional testing against autologous gluten-reactive responder cells. Include fresh-cell assays, FOXP3-TSDR/lineage assessment, viability and activation controls, and antigen/HLA-dependence controls. A cell should only be called functionally suppressive when it reduces responder activation or proliferation under defined conditions.

## Sources

- Cook L et al. 2017. *Circulating gluten-specific FOXP3+CD39+ regulatory T cells have impaired suppressive function in patients with celiac disease.* J Allergy Clin Immunol. DOI: [10.1016/j.jaci.2017.02.015](https://doi.org/10.1016/j.jaci.2017.02.015). PMID: 28283419.
- Jones CM et al. 2026. *Gliadin-specific CD4+ T cells exhibit functional diversity independent of TCR usage or epitope specificity.* Science Advances. DOI: [10.1126/sciadv.aei3175](https://doi.org/10.1126/sciadv.aei3175). PMID: 42826196. PMCID: PMC13632718.


## Important refinement after checking the primary methods and follow-up study

The discrepancy should not be explained by saying that CD39 is simply a nonspecific activation marker and that Cook's population was probably misclassified. That would overstate the evidence in the opposite direction.

Cook et al. (2017) used a 44-hour activation-induced OX40 assay. In their assay, CD25+OX40+CD39+ cells were highly enriched for CD25-high/CD127-low/FOXP3+ Tregs; their follow-up paper reports >80% enrichment and that >85% of the DQ2.5-glia-α1/α2-specific CD25+OX40+CD39+ cells originated from the peripheral FOXP3+ Treg pool. The 2017 paper also reported FOXP3 TSDR demethylation comparable to conventional peripheral Tregs, although the TSDR comparison involved only three celiac samples. Therefore, the Cook finding has meaningful lineage-supporting evidence and should not be dismissed as CD39-only gating.

At the same time, Jones et al. (2026) found ENTPD1/CD39 transcript among genes elevated in one conventional TH1-like cluster, described as including negative regulators. This demonstrates that ENTPD1 expression in a single-cell transcriptome is not by itself sufficient to label a cell as a Treg. It does **not** establish that the Jones effector cells satisfy Cook's CD25+OX40+CD39+ surface gate, nor does it invalidate the Cook assay's validation data.

A 2020 follow-up by Cook et al. independently examined gluten-specific CD39+ regulatory cells from three celiac patients and found an oligoclonal TCR repertoire with public clonotypes. The authors again reported that the OX40/CD25/CD39 gate was >80% enriched for classical FOXP3+ Tregs and that >85% of gluten-specific gated cells originated from peripheral FOXP3+ Tregs. This strengthens the case that a real antigen-specific FOXP3+ regulatory population is being captured, while the small cohort and β-chain-only repertoire analysis limit generalization.

**Revised interpretation:** The ~80% versus ~2% estimates remain unresolved, but the most defensible explanation is a combination of non-equivalent assay-defined populations, denominators, and measurement layers (activation-induced surface phenotype versus direct pMHC binding plus transcriptomic clustering). We do not yet know whether these assays sample the same cells with different sensitivity, whether some Cook-defined cells fall outside the Jones classical Treg cluster, or whether donor/cohort differences contribute. A matched-sample paired assay remains the decisive test.

This correction supersedes any implication that CD39's presence in an effector-cell transcriptomic cluster alone explains the discrepancy.

### Additional source

- Cook L et al. 2020. *Circulating gluten-specific, but not CMV-specific, CD39+ regulatory T cells have an oligoclonal TCR repertoire.* Clinical & Translational Immunology 9:e1096. DOI: [10.1002/cti2.1096](https://doi.org/10.1002/cti2.1096). PMID: 31956412. PMCID: PMC6955237.
