# Research Note: Tolerogenic Antigen Presentation and IL-15-Mediated Regulatory Escape

**Created:** 2026-12-07  
**Status:** Mechanistic synthesis from primary human studies and clinical trial publications; not a systematic review.

## Executive synthesis

The evidence supports a two-sided model of failed tolerance:

1. Gluten-specific CD4+ memory T cells persist and can respond again after gluten exposure.
2. In active intestinal disease, IL-15 can make conventional responder T cells resistant to Treg suppression and weaken TGF-beta/Smad3 regulatory signaling.
3. Antigen delivery to tolerogenic APCs may induce antigen-specific anergy and regulatory cells, but the tolerogenic state of the tissue may determine whether that effect can be maintained.

The key conceptual refinement is that celiac disease may not be explained by a simple lack of regulatory T cells. In some experimental settings, Tregs are present and can be generated, but effector cells resist their suppressive signals.

## 1. Tolerogenic antigen presentation

T cells do not respond to antigen sequence alone. The presenting cell, co-stimulatory and co-inhibitory molecules, cytokines, tissue location, and inflammatory context influence whether antigen recognition produces activation, anergy, deletion, or regulatory differentiation.

### TAK-101: nanoparticle delivery to tolerogenic APCs

TAK-101 packages gliadin in negatively charged PLGA nanoparticles and is given intravenously. The proposed mechanism, based largely on animal/preclinical work, is:
- MARCO scavenger-receptor uptake by APCs in the splenic marginal zone and liver.
- Increased PD-L1 and production of IL-10 and TGF-beta.
- Presentation of gliadin epitopes in a low-inflammatory/tolerogenic context.
- Antigen-specific effector-cell anergy and induction/activation of FOXP3+ Tregs and IL-10-producing Tr1 cells.
- Reduced activation and gut trafficking of gluten-reactive effector cells.

**Critical limitation:** The TAK-101 clinical paper explicitly states that it could not directly assess tissue immune effects in treated humans; the APC-level mechanism is inferred from preclinical models plus peripheral clinical readouts. The human trial did show reduced gluten-stimulated IFN-gamma responses and reduced changes in circulating gut-homing effector populations, but the between-group histology difference was not statistically significant.

Primary source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9053078/

### KAN-101: liver-targeted peptide delivery

KAN-101 conjugates a deamidated alpha-gliadin peptide (KAN0009) to a liver-targeting glycosylation signature. The proposed sequence is receptor-mediated uptake into liver cells, intracellular peptide release/processing, and MHC class I/II presentation to antigen-specific T cells. Proposed tolerance mechanisms include deletion, anergy/clonal exhaustion, and regulatory T-cell induction.

**Important population constraint:** The studied KAN0009 peptide binds HLA-DQ2.5 but not HLA-DQ8. Thus this particular molecule is not a universal celiac antigen solution; HLA restriction is part of the design. The phase 1 trial enrolled HLA-DQ2.5-positive adults.

Sources:
- https://pubmed.ncbi.nlm.nih.gov/37329900/
- https://cdn.clinicaltrials.gov/large-docs/77/NCT06001177/Prot_000.pdf

## 2. IL-15: a mechanism for regulatory escape

### Hmida et al. 2012 — responder cells resist Treg suppression

Investigators isolated intraepithelial lymphocytes (IELs) and lamina propria lymphocytes (LPLs) from duodenal biopsies and compared their susceptibility to suppression by peripheral Tregs. In active celiac disease, intestinal lymphocyte proliferation and IFN-gamma production were less inhibited by Tregs than in controls (P<.01). IELs from the tested patients were unable to respond to Treg suppression. Resistance in LPLs and peripheral cells was associated with higher serum IL-15 in patients with villous atrophy.

**Interpretation:** This supports an effector/responder-cell resistance model. It does not prove that every patient has the same defect or that IL-15 is the only cause.

Primary source: https://pubmed.ncbi.nlm.nih.gov/22108452/

### Ben Ahmed et al. 2009 — PI3K pathway

This human-cell study found a counterintuitive dual role for IL-15:
- IL-15 did not prevent TGF-beta-associated generation of regulatory cells in the tested in-vitro conditions.
- IL-15 did make conventional CD4+ and CD8+ responder cells resistant to Treg suppression.
- The resistance was linked to PI3K pathway activation and was not explained by rescue from apoptosis.

**Interpretation:** The defect can reside in the responder cell rather than in Treg generation or intrinsic Treg suppressive machinery.

Primary source: https://pubmed.ncbi.nlm.nih.gov/19454671/

### Benahmed et al. 2007 — interference with TGF-beta/Smad3

This study used human T cells and intestinal biopsy/organ-culture methods. IL-15 impaired Smad3-dependent TGF-beta signaling downstream of Smad3 nuclear translocation, associated with sustained JNK/c-Jun activation. In active-disease biopsies, anti-IL-15 antibody or c-Jun antisense treatment restored TGF-beta/Smad-dependent transcriptional responses ex vivo.

**Interpretation:** IL-15 may undermine a major anti-inflammatory regulatory pathway in intestinal tissue. The ex-vivo restoration is mechanistic evidence, not clinical evidence that IL-15 blockade treats celiac disease.

Primary source: https://pubmed.ncbi.nlm.nih.gov/17324400/

## 3. Integrated working model

1. Persistent antigen-specific memory: gluten-specific CD4+ clonotypes remain available for recall.
2. Inflammatory tissue licensing: gluten exposure and local innate signals can increase IL-15 and other inflammatory mediators.
3. Regulatory escape: IL-15 can act on responder T cells through PI3K and interfere with TGF-beta/Smad3 signaling, making suppression less effective.
4. Tissue injury: intraepithelial effector populations acquire survival and cytotoxic programs that damage epithelial cells.

This is a synthesis across different human cohorts and experimental systems, not a single demonstrated causal pathway.

## 4. Revised hypotheses

### H4 — Tolerance induction may fail when tissue remains IL-15-high

**Hypothesis:** Antigen-specific reprogramming may be insufficient if responder cells in the gut remain resistant to regulatory control.

**Discriminating test:** In a controlled research model, compare antigen-specific tolerization under low- versus high-IL-15 conditions. Measure gluten-specific clonotypes, Treg suppressive function, responder-cell sensitivity to suppression, PI3K/p-AKT activity, TGF-beta/Smad3 transcription, and epithelial injury readouts.

**Falsifier:** If antigen-specific tolerance remains stable and protective despite sustained IL-15 signaling and responder-cell resistance, IL-15 may be less central to durability than predicted.

### H5 — Responder-cell sensitivity may be a better biomarker than Treg count

**Hypothesis:** A functional assay measuring how well patient effector cells respond to Treg suppression may better capture regulatory failure than counting FOXP3+ cells alone.

**Discriminating test:** Pair Treg frequency/phenotype with standardized suppression assays using matched responder cells, with and without IL-15 pathway perturbation. Include blood and intestinal compartments where ethically available.

**Falsifier:** If Treg abundance/function alone explains suppression across compartments and IL-15 pathway status adds no predictive value, this hypothesis is weakened.

### H6 — HLA coverage is a design constraint for peptide tolerance therapies

**Hypothesis:** A peptide-based tolerizing product targeting a single HLA-restricted epitope will have limited applicability unless it covers the relevant HLA backgrounds and immunodominant epitopes.

**Discriminating test:** Map candidate epitopes across HLA-DQ2.5, DQ2.2, and DQ8, then measure antigen-specific T-cell recognition and tolerization in appropriately HLA-stratified samples.

**Falsifier:** A single peptide or construct demonstrates broad, robust tolerance across major celiac-associated HLA backgrounds without loss of specificity.

## 5. Research priorities

1. Trace MARCO+ tolerogenic APC biology to original nanoparticle preclinical papers, not just the clinical paper's proposed model.
2. Determine whether IL-15/PI3K and IL-15/JNK/c-Jun/TGF-beta pathways are parallel, sequential, or cell-subset-specific.
3. Compare IL-15 expression in epithelium versus lamina propria and distinguish soluble cytokine measurements from local trans-presentation.
4. Investigate whether persistent gluten-specific CD4 clonotypes become resistant to suppression in an IL-15-rich environment.
5. Evaluate whether antigen-specific tolerance studies measure stable regulatory phenotypes after treatment withdrawal.
6. Map HLA restrictions and epitope coverage across candidate peptide platforms.

## Evidence boundaries

- TAK-101's APC mechanism is proposed from preclinical studies; it was not directly measured in human gut or liver tissue in the clinical trial.
- KAN-101's mechanism is described in the sponsor protocol and phase 1 publication; HLA-DQ2.5 restriction is a product-design limitation.
- IL-15-mediated Treg resistance and TGF-beta pathway interference are supported by human cell/biopsy experiments, but not by trials proving clinical benefit from IL-15 blockade.
- These mechanisms are not grounds for gluten exposure or treatment changes.


## New primary preclinical evidence: liver APC redundancy

Casey et al. (2022) examined antigen-conjugated PLGA nanoparticles in a mouse model of relapsing-remitting experimental autoimmune encephalomyelitis (EAE), not celiac disease. After intravenous delivery, particles accumulated mainly in the liver and associated with both Kupffer cells (KCs) and liver sinusoidal endothelial cells (LSECs). Both cell types showed PD-L1 expression and tolerogenic features; co-cultures indicated KC-associated IL-10/PGE2 and LSEC-associated PGE2 secretion.

A key result: KCs were sufficient but not necessary for tolerance. Depleting KCs did not abolish the effect, consistent with redundant tolerogenic capacity from LSECs. The spleen was dispensable in this model.

**Why this matters:** The simple story that MARCO-positive splenic macrophages are the single critical target is probably too narrow. Liver endothelial cells and macrophages may provide overlapping antigen-presentation/tolerance pathways.

**Important platform distinction:** Casey et al. studied antigen-conjugated PLGA particles in EAE, whereas TAK-101 encapsulates gliadin in PLGA nanoparticles and is studied in celiac disease. The shared material/platform family is mechanistically informative, but these are not identical products or disease models.

Primary source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11225973/

### Updated APC hypothesis

**H7 — Durable antigen-specific tolerance may depend on redundant liver APC networks.**

Hypothesis: Multiple hepatic APC populations (including KCs and LSECs) can contribute to tolerance induction, and redundancy may make the response more robust than targeting a single cell type.

Discriminating test: Determine which hepatic APC subsets actually take up TAK-101-like gliadin-encapsulated particles, present relevant gliadin epitopes, and induce antigen-specific anergy/regulatory phenotypes. Separate uptake from productive antigen presentation and from functional tolerance.

Falsifier: A single APC population is shown to be necessary and sufficient in a celiac-relevant model, with no compensatory contribution from other liver APC populations.
