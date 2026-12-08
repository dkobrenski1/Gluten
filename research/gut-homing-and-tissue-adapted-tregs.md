# Gut-homing and tissue-adapted regulatory T cells: implications for celiac eTreg design

**Question:** If gluten-specific engineered Tregs can suppress pathogenic T cells, can enough of them reach the relevant intestinal sites, remain there, and preserve stable suppressive identity?

## Executive synthesis

The current celiac-specific engineered-Treg proof of concept (Porret et al. 2025; LIT-0018) demonstrates antigen-specific suppression and bystander suppression across two tested HLA-DQ2.5 gluten epitopes in a transgenic mouse model. It does not establish a complete clinical cell product: the abstract describes intestinal migration of engineered effector T cells, while engineered Tregs suppress effector proliferation and gut migration. A separate human Treg-engineering study shows that gut-homing properties can be induced in human Tregs using retinoic acid, but this was not combined with gluten-specific TCR editing or tested in celiac disease.

This suggests a modular research architecture:
1. **Recognition module:** gluten-specific TCR, HLA-restricted.
2. **Trafficking module:** gut-homing receptors such as α4β7 and CCR9, with tissue access validated functionally.
3. **Stability module:** durable FOXP3-lineage commitment and suppressive function under inflammatory stress.
4. **Safety/function module:** antigen-dependent activation, limited off-target suppression, and tissue-protective activity.

This is a conceptual engineering framework, not a validated therapeutic design.

## Evidence

### 1. Human Tregs can be programmed for gut homing

Hoeppli et al. 2019 (LIT-0035; PMID 29766641) generated homing-receptor-tailored human Tregs from pediatric thymus or adult blood. Retinoic-acid exposure during expansion induced α4β7 and CCR9. These RA-Tregs showed increased suppressive capacity and functional markers, migrated to healthy and inflamed intestine after injection into mice, and retained epigenetic stability and suppressive function after prolonged inflammatory exposure.

**Why it matters:** this provides independent evidence that trafficking can be an engineered property of human Tregs, rather than something to assume from their origin or activation state.

**Limitations:** not celiac-specific; migration was assessed in mice; these were not gluten-specific TCR-edited Tregs. It is unknown whether adding the gut-homing program to Porret-style eTregs preserves TCR expression, activation thresholds, suppressive potency, viability, and manufacturing yield.

### 2. The human small-intestinal Treg compartment is heterogeneous

Chauhan et al. 2023 (LIT-0036; PMID 36893861) characterized human small-intestinal FOXP3+ CD4 Tregs. They found at least two functionally distinct populations based on Helios expression. Helios-negative Tregs could produce IL-17, IFN-γ and IL-10 after stimulation; Helios-positive cells produced very low levels of these cytokines. Both populations expanded substantially in active celiac lesions. Donor Helios-negative Tregs persisted at least one year in transplanted human duodenum.

**Why it matters:** a simple marker panel can misclassify cells. FOXP3 positivity, Helios positivity, or persistence alone does not establish durable suppressive function. Functional suppression and lineage stability must be measured directly.

**Limitations:** observational human tissue work. It does not show that Helios-negative cells are pathogenic, that Helios-positive cells are always protective, or that long-term persistence equals effective tolerance.

## What is missing from the celiac eTreg study?

Porret et al. 2025 (LIT-0018) establishes a compelling antigen-specific proof of concept, but several product-level questions remain:
- Do the gluten-specific eTregs themselves efficiently enter and persist in the small-intestinal mucosa, rather than only suppressing effector-cell migration?
- Can α4β7/CCR9 gut-homing programming be added without compromising TCR signaling or suppressive function?
- Do the engineered cells access the relevant microanatomical niches: Peyer's patches, gut-draining lymph nodes, lamina propria, and sites adjacent to epithelium?
- Do they remain stable under IL-15, IL-6, IL-1β and other inflammatory conditions found in active disease?
- Does tissue presence translate into reduced epithelial injury, not merely lower effector-cell proliferation?

## Proposed evaluation framework

A staged preclinical evaluation should separate:

| Domain | What to establish |
|---|---|
| Antigen recognition | Correct HLA restriction, epitope specificity, activation threshold, no unintended reactivity |
| Gut trafficking | α4β7/CCR9 expression plus functional migration and tissue localization |
| Tissue retention | Persistence versus transient passage; location relative to relevant antigen-presenting cells and epithelial injury |
| Lineage stability | FOXP3, HELIOS, TSDR methylation and functional suppression after inflammatory challenge and cytokine withdrawal |
| Suppressive potency | Suppression of same-epitope and bystander gluten-specific effectors under IL-15-conditioned conditions |
| Tissue protection | Reduced epithelial apoptosis/cytotoxic injury in a suitable human tissue model |
| Safety | Antigen dependence, off-target suppression, cytokine release, unwanted effector conversion, and controllability |

## Updated hypotheses

- **H24 — Trafficking is a separate limiting variable:** celiac-specific eTregs may suppress effectively in vitro yet fail to achieve adequate intestinal exposure unless gut-homing properties are present. Plausible from independent human Treg engineering; not tested in the celiac eTreg study.
- **H25 — Modular TCR plus homing engineering is feasible:** α4β7/CCR9 programming may be combined with gluten-specific TCR replacement while preserving potency and stability. This is an engineering hypothesis requiring direct testing.
- **H26 — Treg marker positivity is insufficient:** stable suppressive function, rather than FOXP3/Helios phenotype alone, should define product quality. Supported by human intestinal Treg heterogeneity and inflammatory Treg-stability research.
- **H27 — Local persistence may matter more than circulating frequency:** cell counts in blood may not predict adequate small-intestinal tissue exposure. Needs direct biodistribution and functional tissue studies.

## Highest-value next experiment concept

A head-to-head comparison of otherwise matched gluten-specific eTregs with and without gut-homing programming, assessing:
- TCR expression and antigen-triggered activation;
- functional suppression of gluten-specific effector cells;
- migration into intestinal tissue and localization;
- FOXP3/TSDR stability under inflammatory conditions;
- epithelial protection in a relevant human tissue model.

The experiment should not infer success from receptor expression or cell counts alone. The decisive endpoint is durable, antigen-dependent suppression associated with tissue protection.

## Sources

- Porret et al. 2025, *Science Translational Medicine*, PMID 40106579, DOI 10.1126/scitranslmed.adr8941: https://pubmed.ncbi.nlm.nih.gov/40106579/
- Hoeppli et al. 2019, *American Journal of Transplantation*, PMID 29766641, DOI 10.1111/ajt.14936: https://pubmed.ncbi.nlm.nih.gov/29766641/
- Chauhan et al. 2023, *Journal of Allergy and Clinical Immunology*, PMID 36893861, DOI 10.1016/j.jaci.2023.02.030: https://pubmed.ncbi.nlm.nih.gov/36893861/
- Ho et al. 2026, *Nature Immunology*, PMID 42768223, DOI 10.1038/s41590-026-02655-8: https://pubmed.ncbi.nlm.nih.gov/42768223/

## Review status

LIT-0035 and LIT-0036 are seed records. Abstracts and accessible article material were reviewed; detailed figure-level extraction remains incomplete. This synthesis combines celiac-specific evidence with non-celiac Treg-engineering evidence and labels the extrapolation explicitly. No clinical efficacy or durable gluten tolerance has been established.
