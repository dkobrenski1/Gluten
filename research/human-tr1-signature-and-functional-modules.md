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


## Additional validation context and limits (reviewed 2026-12-07)

The Cepika et al. paper does not apply its 68-up/13-down signature only to its alloantigen-induced reference cells. It also applies the signature/ScType approach to published human solid-tumor CD4 datasets and to scATAC-seq data. The authors report Tr1-like clusters with expected markers and chromatin features across renal-cell carcinoma, colorectal cancer and triple-negative breast cancer datasets. This supports the idea that the signature captures a recurring human Tr1-associated program across more than one experimental context.

However, this is not independent validation in celiac disease. Tumor-associated CD4 states can be strongly activated, cytotoxic and IFNG-positive, and the authors themselves note that Tr1-like states can overlap with other phenotypes. In the celiac comparison, a high score must therefore not be interpreted as proof of suppressive function or stable lineage.

A useful caution from the paper's own in-vivo section: the candidate peripheral-blood cluster C8 expressed Tr1-associated genes together with GZMA, GZMB and IFNG, and also expressed CXCL13. The authors labelled it **Cytotoxic/Tr1**, explicitly allowing that it may contain a mixture of Tr1 and cytotoxic/Th1 cells. MAF expression was highest in C8 but was also present in effector clusters. This is direct support for keeping Tr1, cytotoxicity, IFN/inflammation and Tfh/Tph modules separate in any cross-study scoring.

The expanded downregulated panel includes FOXP3 and IKZF2 as conventional Treg exclusion markers, as well as RORC/IL23R/CCR6, BCL6/CXCR5 and GATA3 to exclude Th17, Tfh and Th2 states. These should be treated as lineage-discrimination features within the authors' specific scoring method—not as universal biological requirements for every regulatory cell. In particular, a mixed tissue sample or transitional population could contain FOXP3/IKZF2-positive Tregs alongside Tr1 cells; a negative score for these genes does not establish suppressive activity.

**Practical consequence:** before scoring Jones et al. gluten-specific CD4 cells, obtain the exact Table S12 membership and directionality from the supplementary data, reproduce the authors' signature construction as closely as possible, and report separate positive Tr1, negative lineage-exclusion, activation/IFNG, cytotoxicity and Tfh/Tph modules. Perform donor-level summaries (n=4), not cell-level inferential statistics. Treat any resulting state as a candidate transcriptional phenotype requiring functional confirmation.

Source: Cepika et al., Sci Adv 2026;12(28):eaec6358, especially the Tr1 signature definition and peripheral-blood/tumor validation sections: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/


## Functional interpretation: Tr1 cytotoxicity is target-dependent, not synonymous with tissue damage

The 2026 Cepika study explicitly describes human Tr1 suppression as involving IL-10, CTLA-4 and PD-1/PD-L1, and also notes that Tr1 cells can suppress effector T cells by killing myeloid antigen-presenting cells required for their activation. Its antigen-induced Tr1 cells express granzymes and can degranulate. Thus, granzyme expression can be part of a regulatory mechanism when the target is an antigen-presenting cell.

This matters for celiac disease because a gluten-specific Tr1 cell might theoretically reduce pathogenic recall by acting on a cognate or nearby antigen-presenting cell, even if it expresses cytotoxic machinery. That would be mechanistically distinct from cytotoxic IEL-mediated epithelial injury. The cell type, target, antigen dependence, anatomical location and downstream tissue effect all need to be identified.

The following distinctions should be preserved in future analysis:

| Cell / mechanism | Potential target | Functional consequence to test |
|---|---|---|
| Tr1 regulatory cytotoxicity | Myeloid APC presenting cognate antigen | Reduced APC availability or costimulation; reduced activation of pathogenic gluten-specific CD4 cells |
| Tr1 cytokine/checkpoint suppression | Effector T cells and APCs | Reduced proliferation, cytokine output or antigen presentation |
| Cytotoxic IEL activity | Intestinal epithelial cells | Epithelial apoptosis/injury and villous damage |
| Cytotoxic/Th1-like CD4 state | Variable; may include APCs or tissue targets | Must be established experimentally; transcriptomic labels alone are insufficient |

**Celiac-specific evidence gap:** the Cepika data are alloantigen-specific, and the described APC-killing mechanism is not demonstrated for gluten-specific Tr1 cells in celiac mucosa. The hypothesis that gluten-specific Tr1 cells delete or disable gliadin-presenting APCs is plausible but currently unproven.

### Experiments that would distinguish regulatory APC killing from epithelial injury

1. Compare killing of HLA-DQ2.5/8+ myeloid APCs presenting cognate gliadin peptides versus irrelevant peptide, with antigen-free and HLA-blocked controls.
2. Measure APC viability, HLA-DQ/peptide presentation, CD80/CD86, IL-10 and subsequent activation of fresh gluten-specific responder T cells.
3. Separately measure epithelial-cell injury in organoid/epithelial co-cultures, with and without IELs, and distinguish granzyme-mediated killing from cytokine-mediated effects.
4. Perturb granzyme/perforin pathways in Tr1 cells while independently measuring suppression through IL-10 and CTLA-4/PD-1 pathways. This can determine whether cytotoxicity is required for suppression or merely accompanies the phenotype.
5. Test whether APC-targeted suppression persists after removal of IL-10/DC-10 conditioning and after inflammatory cytokine exposure.

The aim is not to eliminate every cytotoxic feature from a candidate Tr1 product. It is to preserve regulatory functions while preventing unintended epithelial toxicity and maintaining antigen specificity.

## Signature interpretation refinement

Because bona fide human Tr1 cells can express GZMA, GZMB, GNLY and CCL5, these genes must not be used as blanket exclusion markers for Tr1 identity. Instead:
- retain a positive Tr1 regulatory module (for example IL10, LAG3, CTLA4, FURIN, PDCD1, MAF, BHLHE40, CXCR6, subject to exact source-list verification);
- score cytotoxic machinery separately;
- score IFN/inflammatory activation separately;
- score conventional lineage exclusion separately;
- require orthogonal functional evidence before calling a population suppressive or epithelial-protective.

Source: Cepika et al., Sci Adv 2026;12(28):eaec6358, particularly the introduction, Tr1 functional characterization, and signature discussion: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/


## Celiac epithelial antigen presentation changes the Tr1 target-safety question (2026-12-08)

A critical refinement comes from two distinct human celiac epithelial studies:

- Rahmani et al. (2024, *Gastroenterology*, DOI 10.1053/j.gastro.2024.07.008; PMID 39128638) found MHC class II expression in active celiac patient epithelium and showed that HLA-DQ2.5-expressing intestinal epithelial organoid monolayers can present gluten and activate CD4 T cells. IFN-gamma increased epithelial MHC-II expression in the organoid model. The patient observation is human tissue; the functional presentation experiments used organoid/transgenic-mouse systems.
- Johnson et al. (2026, *PNAS*, DOI 10.1073/pnas.2525433123; PMID 41642982) reported IFN-gamma-associated HLA changes in villous enterocytes and proximity interactions between intraepithelial CTL TCRs and enterocyte HLA-E/HLA-B, but not HLA-DR. This is a separate class-I/HLA-E/IEL observation; it should not be conflated with HLA-DQ2.5 class-II presentation to CD4 cells. The TCR ligand specificity and functional killing mechanism remain incompletely resolved.

**Design consequence:** the phrase “kill gliadin-presenting APCs” is too broad to serve as a safety specification. In an inflamed celiac mucosa, epithelial cells may themselves acquire antigen-presenting capacity. A Tr1-like cell activated by cognate peptide-HLA-II could, in principle, encounter antigen on both professional APCs and epithelium; whether it would kill either target is unknown. The Cepika Tr1 APC-killing result is from an alloantigen-specific system and does not establish target restriction in celiac tissue.

The functional safety matrix must therefore include at least: (1) professional myeloid APCs; (2) HLA-DQ2.5/8+ B cells; (3) IFN-gamma-conditioned HLA-DQ2.5/8+ epithelial cells with and without cognate peptide; and (4) epithelial cells exposed to inflammatory cytokines without cognate gluten presentation. For each, separately measure Tr1 activation, degranulation, target-cell viability, antigen-presentation capacity and downstream gluten-specific responder activation. Include irrelevant peptide, HLA-DQ blockade and antigen-free controls. A useful outcome would be suppression of pathogenic responder activation without epithelial-cell loss or barrier impairment.

This is a mechanistic safety question, not evidence that Tr1 cells currently damage celiac epithelium. No celiac-specific Tr1/epithelial killing experiment has been identified in the reviewed sources.

Sources: Rahmani et al., https://pubmed.ncbi.nlm.nih.gov/39128638/ ; Johnson et al., https://pubmed.ncbi.nlm.nih.gov/41642982/ ; Cepika et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC13353415/.
