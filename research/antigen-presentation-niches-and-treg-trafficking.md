# Antigen-presentation niches and regulatory T-cell trafficking in celiac disease

**Purpose:** refine the tissue-targeting problem for gluten-specific engineered regulatory T cells (eTregs). The central distinction is between (1) where gluten antigen is captured and presented, (2) where gluten-reactive T cells are activated, and (3) where local tissue injury must be suppressed.

## Executive conclusion

“Gut homing” is not a single destination. Celiac-relevant immune activity spans intestinal lamina propria, Peyer’s patches, gut-draining mesenteric lymph nodes, and the epithelial compartment. A 2025 JCI Insight study provides a mechanistic route connecting these sites: in a DQ2-transgenic mouse model, intestinal CD103+ dendritic cells use a TG2/LRP1 pathway to process gluten antigen and migrate from the lamina propria and Peyer’s patches to mesenteric lymph nodes, where they engage T cells. The same paper reports TG2/LRP1 activity in human CD14+ blood cells and an increased beta7-integrin-positive dendritic-cell subset in active celiac disease.

This supports a **two-compartment therapeutic design question**:
- Can antigen-specific regulatory cells access or be activated in gut-associated lymphoid tissue and mesenteric lymph nodes, where antigen presentation occurs?
- Can they also reach the intestinal lamina propria and relevant epithelial-adjacent niches, where effector activity and tissue injury occur?

It does **not** establish that a therapeutic Treg must permanently reside in either compartment, nor that a single engineered cell product can optimally cover both.

## 1. Direct celiac-relevant antigen-presentation evidence

Yang et al. 2025 (LIT-0037; JCI Insight; PMID 40875488; DOI 10.1172/jci.insight.196102) identified intestinal CD103+ dendritic cells with cell-surface TG2 and LRP1-associated antigen uptake. The proposed pathway couples gluten-peptide deamidation to receptor-mediated endocytosis and lysosomal concentration.

In DQ2-transgenic mice exposed to defined gluten peptide:
- CD103+ DCs in the intestinal lamina propria and Peyer’s patches captured antigen.
- Antigen-loaded DCs were detected in mesenteric lymph nodes.
- These cells engaged T cells in the draining lymphoid compartment.
- Gluten antigen presentation was associated with increased intestinal TG2 activity.

The study also found TG2/LRP1 pathway activity in human CD14+ peripheral-blood cells. A beta7-integrin-positive dendritic-cell subset was elevated in active celiac disease compared with non-celiac controls and people on a gluten-free diet.

**Evidence boundary:** the migration and T-cell engagement sequence was demonstrated in DQ2-transgenic mice. The human component supports pathway relevance in circulating cells but does not prove that the same cells migrate from human intestine to lymph nodes. The human blood sample was small. This is not a Treg-treatment study.

## 2. What the celiac eTreg study adds

Porret et al. 2025 (LIT-0018; PMID 40106579) showed that human gluten-specific TCR-engineered Tregs can suppress engineered effector cells in a DQ2.5-transgenic mouse model. The paper describes gluten-exposed effector cells colocalizing with dendritic and B cells in Peyer’s patches and gut-draining lymph nodes, and migrating to intestine. eTregs specific for one epitope suppressed effector proliferation and gut migration, including a second epitope-specific effector population.

Important distinction: the study demonstrates eTreg-mediated suppression of effector-cell proliferation and gut migration; it does not establish that the eTregs themselves efficiently enter and persist in every relevant intestinal and lymphoid niche. That remains a product-level question.

## 3. Entry is not retention

Gut entry and tissue retention should be measured as separate functions.

- **Intestinal entry:** alpha4beta7 interaction with MAdCAM-1 and CCR9 response to CCL25 are established components of small-intestinal trafficking. Hoeppli et al. 2019 (LIT-0035) showed retinoic-acid conditioning can induce alpha4beta7/CCR9 on human Tregs and support intestinal migration in mice.
- **Lymphoid recirculation:** CCR7 and CD62L are associated with lymph-node homing/recirculation. Retaining these functions may matter if the therapeutic objective includes surveying antigen presentation in draining lymph nodes. This is a design hypothesis for celiac eTregs, not a tested requirement.
- **Tissue retention:** CD69 can antagonize S1PR1-mediated egress; reduced KLF2/S1PR1 and, in some populations, CD103/E-cadherin interactions contribute to tissue-resident programs. These markers are not interchangeable with functional persistence.
- **Marker caution:** CD103 is not a universal marker of human CD4 tissue-resident cells, and CD69 can be broadly expressed in gut T cells. A marker panel alone cannot establish durable, useful residency.

A permanently tissue-retained eTreg could be valuable for local suppression but might sacrifice recirculation and access to other antigen-presentation sites. Conversely, a recirculating eTreg could survey lymphoid sites but provide insufficient local density near the epithelium. The trade-off should be measured, not assumed.

## 4. Revised modular design framework

| Module | Candidate feature or function | Required evidence |
|---|---|---|
| Antigen recognition | DQ2.5-restricted gluten-specific TCR; eventually broadened HLA/epitope coverage | Correct specificity, activation threshold, no unintended reactivity |
| Lymphoid access | Preserve or program lymph-node recirculation (e.g. CCR7/CD62L where appropriate) | Functional access to Peyer’s patches/draining nodes and antigen-dependent activation |
| Intestinal entry | alpha4beta7/CCR9 | Functional migration into small-intestinal tissue, not marker expression alone |
| Local retention | Context-appropriate residency program; do not assume CD69/CD103 are universally desirable | Longitudinal tissue persistence, spatial localization, retained suppression |
| Lineage stability | FOXP3/TSDR stability and functional suppression under inflammation | Stable identity and function after repeated stimulation, cytokine exposure and withdrawal |
| Tissue protection | Suppress gluten-reactive effectors and downstream epithelial injury | Reduced epithelial apoptosis/cytotoxicity and preserved tissue architecture |

A reasonable first experiment is not to force all modules into one maximal phenotype. Compare matched gluten-specific eTregs with (A) gut-entry programming, (B) preserved lymphoid recirculation, and (C) a combined/retention-biased program. Track both lymphoid and intestinal compartments. Evaluate functional suppression and tissue protection, not just cell counts.

## 5. New hypotheses and decision points

- **H28 — Celiac antigen presentation is a multi-site target:** gluten-specific regulation may need to operate in both gut-associated lymphoid tissue/mesenteric lymph nodes and intestinal tissue. Supported by mouse antigen-presentation mapping and the celiac eTreg model; not proven as a therapeutic requirement in humans.
- **H29 — Maximal tissue residency may be counterproductive:** forcing a strong retention phenotype could reduce lymphoid recirculation or access to additional sites. This is a general trafficking trade-off to test, not a demonstrated failure mode for celiac eTregs.
- **H30 — Entry and retention need separate release criteria:** alpha4beta7/CCR9 expression or short-term tissue accumulation should not be treated as evidence of durable local suppression.
- **H31 — The antigen-presenting cell may be a better spatial anchor than the epithelial lesion:** eTregs may need to be positioned near antigen-presenting DCs in lymphoid niches to activate, then suppress effectors locally. This is a testable design hypothesis.

## 6. Safety and interpretation cautions

Tissue residency is not automatically beneficial. Resident lymphocytes can be protective or pathogenic depending on their specificity and function. CD69/CD103 expression does not prove a regulatory phenotype. Moreover, IL-15 can support survival of tissue-resident memory populations while also contributing to celiac inflammatory pathways; broad IL-15 manipulation could affect more than pathogenic cells. Any proposed intervention must distinguish regulatory-cell persistence from persistence of cytotoxic or inflammatory cells.

## Sources

- Yang et al. 2025. “A dendritic cell population responsible for transglutaminase 2-mediated gluten antigen presentation in celiac disease.” *JCI Insight* 10(19):e196102. PMID 40875488. DOI 10.1172/jci.insight.196102. https://pubmed.ncbi.nlm.nih.gov/40875488/
- Porret et al. 2025. “T cell receptor precision editing of regulatory T cells for celiac disease.” *Science Translational Medicine* 17(790):eadr8941. PMID 40106579. DOI 10.1126/scitranslmed.adr8941. https://pubmed.ncbi.nlm.nih.gov/40106579/
- Hoeppli et al. 2019. “Tailoring the homing capacity of human Tregs for directed migration to sites of Th1-inflammation or intestinal regions.” *American Journal of Transplantation*. PMID 29766641. DOI 10.1111/ajt.14936. https://pubmed.ncbi.nlm.nih.gov/29766641/
- Chauhan et al. 2023. “Human small intestine contains 2 functionally distinct regulatory T-cell subsets.” *Journal of Allergy and Clinical Immunology*. PMID 36893861. DOI 10.1016/j.jaci.2023.02.030. https://pubmed.ncbi.nlm.nih.gov/36893861/
- General tissue-resident T-cell background: “Tissue-Resident Immune Cells in Humans.” https://pmc.ncbi.nlm.nih.gov/articles/PMC11194112/

## Review status

LIT-0037 is a seed record. The published primary article and accessible full text were reviewed at abstract and selected methods/results level; detailed figure-level extraction remains incomplete. The central trafficking sequence is mouse evidence, with limited human peripheral-blood support. No clinical efficacy or durable gluten tolerance has been established.
