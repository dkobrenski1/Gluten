# Manufacturability and genomic safety of gluten-specific engineered Tregs

**Purpose:** assess whether the celiac eTreg concept can become a reproducible, testable cell product. This synthesis separates the biological construct from the manufacturing process and the release criteria needed to justify clinical translation.

## Executive conclusion

Porret et al. 2025 provide a compelling proof of concept: human Tregs can undergo orthotopic TCR replacement by homology-directed repair and acquire gluten specificity. But a clinical product needs more than a correctly edited receptor. It must reliably contain the intended cells, preserve a stable suppressive lineage, avoid unintended genomic damage, retain potency after manufacture and storage, and have a defensible safety-control strategy.

There are useful human precedents from cancer T-cell therapy:
- Multiplex CRISPR editing and engineered T-cell infusion have been performed in first-in-human trials.
- Precision endogenous TCR replacement has been used in a phase I clinical setting.
- Chromosomal translocations and chromosome loss have been documented as real editing-associated risks, and manufacturing conditions can alter those risks.

**Crucial limitation:** these clinical precedents used antitumor effector T cells, often in heavily pretreated cancer patients. They do not establish safety of a long-lived immunosuppressive Treg product for celiac disease. Risk tolerance and required evidence would be different.

## 1. What Porret et al. actually establishes

Porret et al. 2025 (LIT-0018; PMID 40106579; DOI 10.1126/scitranslmed.adr8941) used homology-directed repair to replace endogenous TCR specificity in human CD4 T cells and Tregs with HLA-DQ2.5-restricted gluten-reactive TCRs. The paper reports five validated TCRs and focuses on two immunodominant epitopes. The engineered Tregs showed antigen-dependent suppressive activity and bystander suppression in a DQ2.5-transgenic mouse model.

This is an important biological demonstration, but the article is not a clinical manufacturing validation study. It does not establish:
- a reproducible GMP manufacturing process or commercial-scale yield;
- a final release specification for identity, purity, potency or genomic integrity;
- long-term stability after cryopreservation and repeat stimulation;
- absence of clinically relevant off-target edits, large deletions, translocations or chromosome abnormalities in the final product;
- a controllable means to eliminate the cells if they become unstable or cause excessive immunosuppression;
- clinical safety or efficacy in people with celiac disease.

The meeting abstract associated with the work describes AAV and CRISPR-Cas9 technologies for HDR, but product-level claims should be checked against the full methods and final paper rather than inferred from the abstract alone.

## 2. Clinical precedent: useful, but not a direct safety bridge

### Non-viral precision TCR replacement

Foy et al. 2023 (LIT-0038; Nature; PMID 36356599; DOI 10.1038/s41586-022-05531-1) reported a clinical-grade non-viral CRISPR-Cas9 approach that disrupted endogenous TRAC/TRBC and inserted a neoantigen-specific TCR at the TRAC locus. Sixteen heavily pretreated patients with refractory solid tumors received engineered products in a phase I trial.

**What transfers:** endogenous TCR replacement can be developed into a clinical manufacturing process and administered to humans.

**What does not transfer automatically:** this was antitumor effector-cell therapy in patients with advanced cancer, not an immunosuppressive Treg product for a chronic autoimmune condition. The process and risk-benefit balance differ.

### Multiplex CRISPR clinical experience and translocations

Stadtmauer et al. 2020 (LIT-0039; Science; PMID 32029687; DOI 10.1126/science.aba7365) treated three patients with refractory cancer using T cells edited at TRAC, TRBC and PDCD1 and then transduced with an NY-ESO-1 TCR. Engineered cells persisted for up to nine months. Chromosomal translocations were detected, although their frequency decreased over time.

This is not evidence that the Porret process has the same translocation rate. It is evidence that multiple double-strand breaks can create genomic rearrangements that need direct measurement.

### Chromosome loss

Tsuchida et al. 2023 (LIT-0040; Cell; PMID 37794590; DOI 10.1016/j.cell.2023.08.041) systematically studied CRISPR editing in primary human T cells. They found partial or whole loss of targeted chromosomes in some edited cells, with affected cells persisting in culture. A modified manufacturing process reduced chromosome loss while largely preserving editing efficacy.

**Implication:** edit efficiency alone is an inadequate quality metric. A product can have a high proportion of correctly edited cells and still contain cells with unwanted genomic abnormalities. The exact risk depends on the guide, locus, cell activation state, repair template and manufacturing conditions.

## 3. Treg-specific product risks

An eTreg has risks beyond those of a conventional engineered T cell.

1. **Lineage instability:** loss of stable FOXP3 expression or regulatory epigenetic identity could reduce suppression or permit inflammatory conversion. TSDR demethylation, FOXP3 stability and functional suppression should be measured together.
2. **Excessive or misplaced suppression:** antigen specificity should constrain activation, but bystander suppression is also part of the intended mechanism. The boundary between useful local regulation and unwanted suppression of nearby protective responses must be measured.
3. **Insufficient potency:** receptor expression is not equivalent to effective suppression. Porret et al. report that suppressive function correlated with high TCR functional activity; receptor signaling strength therefore creates both an efficacy and safety optimization problem.
4. **Genomic abnormalities:** off-target editing, large on-target deletions, translocations, chromosome loss, abnormal copy number and unintended vector integration should be assessed using orthogonal assays appropriate to the actual process.
5. **Manufacturing drift:** expansion, cytokines, editing, selection and cryopreservation may alter phenotype, viability, TCR expression and suppressive potency.
6. **Persistence and reversibility:** a long-lived product may be desirable for durable tolerance, but persistent immunosuppression becomes a liability if the cells lose specificity or stability. A validated elimination or control strategy is worth investigating, though adding a safety switch also adds complexity and potential failure modes.

## 4. Candidate critical quality attributes (CQAs)

These are proposed research attributes, not regulatory-approved specifications.

| Attribute | What should be measured | Why it matters |
|---|---|---|
| Identity | CD4, FOXP3, CD25, low CD127, and product-specific markers | Confirm intended regulatory-cell population |
| Lineage stability | FOXP3 over time, FOXP3-TSDR demethylation, stability after inflammatory challenge | Reduce risk of loss of regulatory identity |
| Antigen specificity | Correct HLA-DQ/peptide recognition; response to target and non-target panels | Constrain activation to intended antigen |
| Receptor integrity | Correct TCR insertion, expression, pairing, and functional signaling | Confirm the engineered receptor is functional |
| Potency | Suppression of gluten-specific responder proliferation and inflammatory output under relevant conditions | Measure biological activity rather than phenotype alone |
| Bystander boundary | Suppression of second gluten epitopes versus unrelated antigen-specific responses | Quantify breadth and limits of local suppression |
| Purity | Residual conventional effector T cells, unwanted subsets, contaminating cells | Avoid unintended inflammatory activity |
| Genomic integrity | On-target structure, off-target edits, large deletions, translocations, copy-number/chromosome abnormalities, vector integration where relevant | Detect editing-related hazards |
| Viability and recovery | Viability, recovery, expansion and phenotype after freeze/thaw if cryopreserved | Ensure consistent delivered dose |
| Stability | Potency and identity after storage, repeated stimulation and cytokine exposure | Assess durability of product function |
| Trafficking | Functional lymphoid access and intestinal entry; tissue localization | Confirm the product reaches the intended sites |
| Controllability | Performance of a validated elimination or control mechanism, if included | Mitigate persistent-cell hazards |

A release strategy should use more than one assay for critical claims. For example, a flow-cytometric phenotype cannot replace a functional suppression assay, and an on-target sequencing readout cannot by itself exclude chromosome loss or complex rearrangements.

## 5. Manufacturing choices that should not be postponed

Pikor et al. 2025 (LIT-0041; PMID 40740779; DOI 10.3389/fimmu.2025.1626085) emphasize that starting-cell source, autologous versus allogeneic design, antigen specificity, isolation phenotype and fresh versus cryopreserved formulation interact with yield, variability, release testing and clinical logistics.

For celiac eTregs, the key early choices are:

- **Autologous versus allogeneic:** autologous avoids donor mismatch/rejection but requires individualized manufacturing and patient-specific release; allogeneic may scale better but introduces immune rejection and persistence concerns.
- **Starting population:** peripheral-blood Tregs are accessible, while thymic Tregs may have different stability characteristics but are not a routine scalable adult source.
- **Editing platform:** AAV-templated HDR versus non-viral donor templates; compare editing efficiency, viability, genomic integrity, process complexity and vector-related risks.
- **TCR replacement versus addition:** endogenous-locus replacement can reduce mispairing and preserve more physiological regulation of expression, but requires precise editing and genomic QC.
- **Fresh versus frozen product:** cryopreservation can improve logistics but may affect viability, phenotype and post-thaw function.
- **Expansion strategy:** must achieve adequate cell numbers without selecting unstable or contaminating conventional T cells.

No single choice is established as best for celiac disease. The construct and process should be co-designed rather than optimized independently.

## 6. Proposed staged development logic

This is a research framework, not a clinical protocol.

**Stage A — Construct confirmation**
- Confirm exact on-target replacement and receptor expression.
- Demonstrate antigen-dependent activation and suppression.
- Quantify residual endogenous TCR and receptor mispairing.

**Stage B — Functional identity**
- Test suppressive potency against gluten-specific effectors.
- Challenge cells with IL-15 and other celiac-relevant inflammatory conditions.
- Measure FOXP3/TSDR stability and inflammatory conversion over time.

**Stage C — Genomic integrity**
- Characterize on-target insertions/deletions and larger structural changes.
- Assess plausible off-target sites and unbiased genome-wide hazards.
- Evaluate translocations, chromosome loss/copy number and vector integration where relevant.
- Repeat on the final manufactured product, not only an early research intermediate.

**Stage D — Product robustness**
- Test multiple donors and independent manufacturing runs.
- Compare fresh and cryopreserved product.
- Quantify lot-to-lot variation, yield, viability and potency after storage.

**Stage E — Integrated tissue function**
- Demonstrate access to relevant lymphoid and intestinal compartments.
- Show antigen-dependent suppression and epithelial protection in relevant models.
- Establish persistence, biodistribution and a credible control strategy.

## 7. Updated hypotheses

- **H32 — Genomic integrity is a limiting translation variable:** high TCR-editing efficiency may not predict a genomically clean final Treg product. Supported by human CRISPR T-cell studies; product-specific celiac eTreg risk remains unknown.
- **H33 — TCR signaling strength has a therapeutic window:** stronger TCR activity may improve antigen-triggered suppression but could increase unwanted activation or bystander immunosuppression. Porret et al. support the potency relationship; the safety boundary remains unmeasured.
- **H34 — Treg-specific release criteria must include stability and potency:** FOXP3 or receptor expression alone cannot establish a safe, functional eTreg product.
- **H35 — A control mechanism may be valuable for persistent engineered Tregs:** especially if the intended benefit depends on long-term cell persistence. This is a design hypothesis; adding a switch creates its own reliability and immunogenicity questions.

## 8. Bottom line

The celiac eTreg concept has crossed an important threshold: antigen-specific human Tregs can be engineered and show relevant preclinical function. It has **not** crossed the product-development threshold. The next translational challenge is not merely to improve editing yield. It is to build a product whose antigen specificity, regulatory identity, genomic integrity, tissue behavior and potency can all be demonstrated after the complete manufacturing process.

The most informative near-term comparison would be a matched evaluation of the Porret-style AAV/HDR research process and a non-viral precision-replacement strategy, using the same Treg starting population and TCR where technically feasible. Compare edit fidelity, cell recovery, genomic abnormalities, TSDR/FOXP3 stability, antigen-specific suppression and cryopreservation resilience. This would clarify whether the main bottleneck is biological construct design or manufacturing platform.

## Sources

- Porret et al. 2025. *Science Translational Medicine*. PMID 40106579. DOI 10.1126/scitranslmed.adr8941. https://pubmed.ncbi.nlm.nih.gov/40106579/
- Foy et al. 2023. *Nature*. PMID 36356599. DOI 10.1038/s41586-022-05531-1. https://pubmed.ncbi.nlm.nih.gov/36356599/
- Stadtmauer et al. 2020. *Science*. PMID 32029687. DOI 10.1126/science.aba7365. https://pubmed.ncbi.nlm.nih.gov/32029687/
- Tsuchida et al. 2023. *Cell*. PMID 37794590. DOI 10.1016/j.cell.2023.08.041. https://pubmed.ncbi.nlm.nih.gov/37794590/
- Pikor et al. 2025. *Frontiers in Immunology*. PMID 40740779. DOI 10.3389/fimmu.2025.1626085. https://pubmed.ncbi.nlm.nih.gov/40740779/

## Review status

LIT-0038 through LIT-0041 are seed records. Primary clinical and genomic-safety papers were reviewed at abstract and accessible article level; detailed figure-level extraction remains incomplete. The Treg manufacturing paper is a review, not primary experimental evidence. None of these studies demonstrates clinical safety or efficacy of gluten-specific engineered Tregs.
