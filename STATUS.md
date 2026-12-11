# Project Status

**Last updated:** 2026-12-08  
**Overall status:** Active research foundation  
**Current milestone:** Establish a reproducible cross-study comparison of human Tr1 identity and celiac Tfh-like CD4 states, then prioritize functional tests of antigen-specific reprogramming.

## Mission

Find and evaluate scientifically credible approaches that could ultimately restore durable gluten tolerance in celiac disease. This is an ambitious research goal, not a claim that a cure is near or established.

## Progress at a glance

| Workstream | Status | Intended outcome |
|---|---|---|
| Project definition | Established | Clear mission, scope, and success criteria |
| Literature foundation | In progress | 85 populated records (highest ID: LIT-0092); structured evidence extraction |
| Disease-mechanism map | In progress | Connect antigen-specific memory, regulation, and tissue effector amplification |
| Treatment landscape | Started | Evaluate tolerance platforms and clinical evidence without overstating results |
| AI research assistant | Planned | Source-grounded search, extraction, and synthesis |
| Hypothesis development | In progress | Falsifiable hypotheses with counterevidence and proposed tests |
| Validation and expert review | Planned | Critical review and next-step recommendations |

## Completed

- Created the GitHub project repository and research framework.
- Established literature curation protocol and topic taxonomy.
- Built the initial literature set and structured evidence extraction; it now contains 85 populated records (highest ID: LIT-0092).
- Drafted syntheses on T-cell memory, tolerogenic APCs, HLA/epitope coverage, and regulatory-cell restoration.
- Compared TAK-101 and KAN-101, including the non-significant KAN-101 phase 2a primary histology result.
- Added evidence on persistent gluten-specific CD4 memory, antigen-specific Tregs, IL-15-mediated responder resistance, tissue-resident cytotoxic populations, Tr1 cells, epithelial IEL injury/survival, and IL-21 inflammatory amplification.
- Added a 2025 preclinical engineered-Treg study showing bystander suppression across two DQ2.5 epitopes in a transgenic mouse model.
- Added direct human celiac-tissue evidence that IL-15 impairs intestinal Treg suppression (Zanzi et al. 2011).
- Added a non-celiac mouse proof-of-principle for persistence of antigen-specific Treg enrichment for at least three weeks after treatment cessation (Pham et al. 2021).
- Added 2026 primary human-cell evidence that inflammatory cytokines can destabilize Tregs and that targeted IRF4 regulatory-element editing can preserve suppressive identity in vitro (Ho et al. 2026).
- Added a 2025 ex-vivo human celiac biopsy study in which anti-IL-15 reduced epithelial injury-associated readouts (LIT-0025).
- Added an adjacent 2013 human cancer-immunology study distinguishing intrinsic Treg failure from IL-15-driven effector-cell competitive advantage (LIT-0026).
- Added two mouse studies showing systemic IL-15 deficiency can impair NK-cell biology, antiviral host defense, and long-term memory CD8 T-cell maintenance (LIT-0027–LIT-0028).
- Added a synthesis distinguishing intestinal IL-15 target biology from systemic immune-defense trade-offs.
- Added LIT-0037 (Yang et al. 2025, JCI Insight), identifying a TG2/LRP1 antigen-processing pathway in intestinal CD103+ dendritic cells and mouse migration to mesenteric lymph nodes, with supportive but limited human peripheral-blood findings.
- Added a synthesis separating lymphoid-site antigen presentation, intestinal entry, and tissue retention as distinct eTreg design requirements.
- Added LIT-0038–0040 covering clinical precision TCR replacement, first-in-human multiplex CRISPR T-cell experience, and CRISPR-associated chromosome loss.
- Added LIT-0041, a 2025 review of Treg manufacturing, release testing and regulatory considerations.
- Added a synthesis of eTreg manufacturability and genomic safety, including candidate critical quality attributes and staged preclinical evaluation.

## Current working model

1. Gluten-reactive CD4+ memory clonotypes can persist for years/decades and expand on re-exposure.
2. Regulatory cells can be present and generated, while IL-15-associated responder-cell resistance may weaken regulation in celiac intestinal tissue.
3. Treg-based strategies face two distinct potential failure modes: responder cells may resist suppression, and regulatory cells themselves may lose lineage identity under inflammatory conditions.
4. Antigen-specific Tregs can show bystander suppression in a DQ2.5 mouse model, but breadth, tissue function, durability, and human translation remain unknown.
5. Antigen targets vary with HLA genotype and cereal source; coverage must be demonstrated rather than assumed.
6. Tolerogenic platforms show early human proof-of-concept signals, but durable tolerance is unproven.

This is a provisional organizing model, not an established causal sequence.

## Current research implications

- **Separate responder resistance from Treg instability.** IL-15 studies in celiac tissue mainly implicate impaired suppression of responder cells; the 2026 IRF4 study concerns instability of Tregs under a different inflammatory cytokine cocktail.
- **Do not assume engineered Tregs solve either problem.** The Porret 2025 study did not establish function in IL-15-conditioned celiac responders or long-term persistence in humans.
- **Measure durability directly.** A three-week persistence result in an OVA mouse model is a useful proof-of-principle, not evidence of durable celiac tolerance.
- **Treat Treg lineage stability as an engineering requirement.** FOXP3/HELIOS identity, epigenetic state, and suppressive function should be measured over time and after inflammatory challenge.
- **Do not conflate immune suppression with reprogramming or deletion** of pathogenic memory cells.

## Current added synthesis

- The celiac-relevant DQ8 model indicates that IL-15 in epithelial and lamina-propria compartments contributes differently to tissue injury; both compartments were required for villous atrophy in that model.
- Mouse genetic-deficiency studies show IL-15 is important for NK-cell biology, antiviral defense, and memory CD8 T-cell renewal. These findings do not quantify risks from transient or gut-restricted pharmacologic inhibition, but they make systemic blockade a significant design concern.
- The next question is whether intestinal IL-15 signaling can be selectively modulated while preserving systemic immune functions. This remains an unproven engineering hypothesis.

## Latest research update — IL-15 compartments and downstream pathways

Added LIT-0029 (Di Sabatino et al. 2006) and LIT-0030 (Sarra et al. 2013), strengthening the human mechanistic evidence for epithelial IL-15-driven IEL cytotoxicity/survival and IL-15/Akt/STAT3/IL-21 inflammatory amplification. Created `research/il15-signaling-compartments-and-downstream-pathways.md`. The revised model separates epithelial IEL activation, IEL JAK3/STAT5 survival, lamina-propria Akt/STAT3/IL-21, impaired TGF-beta/Smad3 regulation, and systemic NK/memory-CD8 biology. Localized IL-15 modulation remains a hypothesis, not an established safe delivery strategy.

## Latest update — IL-21 bridge hypothesis

Added LIT-0032 (Fina et al. 2008) and LIT-0033 (Peluso et al. 2007). Celiac biopsy cultures show IL-21 contributes to T-bet/IFN-gamma signaling; separate human-cell assays show IL-21 can make conventional CD4 responders resistant to Treg suppression without reducing Treg survival/FOXP3. The proposed IL-15 → IL-21 → responder resistance to eTregs chain is a cross-study hypothesis, not yet directly tested in celiac engineered-Treg models.

## Latest update — IL-21 counterevidence

Added LIT-0034 (Battaglia et al. 2013). It supports IL-21 effects on Treg development/expansion but found no reversal of mature Treg suppressive activity in its tested human-cell assays, contrasting with Peluso et al. 2007. The IL-21 bridge hypothesis is therefore narrowed: assess Treg development, mature eTreg function, and responder susceptibility as separate endpoints.

- Added gut-homing and tissue-adapted Treg research, including human small-intestinal Treg heterogeneity and the potential modular combination of gut-homing programming with gluten-specific TCR editing.
- Added a compartment-aware IL-15 pathway synthesis, including epithelial IEL activation, JAK3/STAT5 survival, Akt/STAT3/IL-21 amplification, TGF-beta/Smad3 interference, and systemic immune trade-offs.
- Added conflicting human-cell evidence on IL-21 and Treg suppression; separated Treg development, mature Treg function, and responder susceptibility as distinct experimental endpoints.

## Latest research update — antigen-presentation niches and Treg trafficking

Added `research/antigen-presentation-niches-and-treg-trafficking.md`. The 2025 Yang et al. study maps a CD103+ DC TG2/LRP1 pathway in DQ2-transgenic mice, with antigen-loaded DC migration from lamina propria/Peyer's patches to mesenteric lymph nodes. Human peripheral-blood data support pathway relevance but do not prove this migration route in people. The design model now distinguishes lymphoid access, intestinal entry, and tissue retention; maximal tissue residency should not be assumed to be optimal.

## Latest research update — eTreg manufacturability and genomic safety

The celiac eTreg concept now has a more explicit product-development gap. Human cancer T-cell trials show that precision TCR replacement and multiplex CRISPR editing can be administered clinically, but translocations have been observed; a separate primary-cell study documents partial/whole chromosome loss and shows manufacturing conditions can reduce the problem. These are not estimates of risk for the Porret process: they justify product-specific genomic-integrity testing. The new synthesis proposes candidate quality attributes spanning identity, TSDR/FOXP3 stability, antigen specificity, potency, genomic integrity, cryopreservation and controllability. It is a research framework, not a regulatory specification.

## Latest research update — adaptive immunity and epithelial/IEL persistence

Added LIT-0058–0062 and `research/adaptive-immunity-and-epithelial-iel-persistence.md`. The evidence supports antigen-dependent initiation with partly antigen-independent tissue-damage execution: epithelial stress/IL-15 can license cytotoxic IELs to kill enterocytes without conventional TCR recognition at the moment of killing. However, human observations and DQ8 mouse work indicate adaptive gluten-specific immunity and epithelial stress cooperate; IL-15 alone should not be treated as sufficient to explain typical celiac villous atrophy. Mayassi et al. show persistent remodeling of resident gamma-delta IEL subsets after gluten withdrawal, but this is not proof of ongoing injury. A more self-sustaining gluten-independent circuit is most clearly relevant to rare refractory celiac disease, especially type II, and must not be generalized to ordinary celiac disease.

## Latest research update — HLA and antigen coverage

Added LIT-0054–0057 and `research/gluten-antigen-hla-epitope-coverage.md`. Human data show that DQ2.2-only patients recognize a distinct epitope from DQ2.5 patients; highly homologous DQ2.5 alpha- and omega-gliadin epitopes generally recruit distinct T-cell specificities; and five additional wheat gliadin/glutenin epitope cores were identified among previously unexplained clones. The Porret eTreg result remains limited to two DQ2.5 epitopes in a transgenic mouse model. The new synthesis proposes a genotype × epitope × clonotype coverage matrix and explicitly separates HLA breadth from local bystander suppression.

## Latest research update: reprogramming pathogenic T cells

Added LIT-0048–0053 and a synthesis distinguishing anergy, exhaustion and true Tr1 lineage conversion. Human celiac tissue experiments show IL-10-induced hyporesponsiveness; separate human work shows gliadin-specific Tr1 cells suppress pathogenic clones in vitro. pMHCII nanoparticle studies show antigen-experienced autoreactive cells can convert to Tr1 in non-celiac mouse autoimmune models, including regulatory subsets persisting 5–10 weeks after treatment withdrawal. No equivalent reprogramming has been demonstrated for pathogenic gluten-specific memory cells.

## Latest research update: regulatory control of persistent gluten-specific memory

Added LIT-0046–0047 and a synthesis of direct human evidence that gliadin-specific Tr1 cells can suppress pathogenic clones in vitro, alongside evidence that IL-15/inflammation can impair suppression. The analysis distinguishes persistent but quiescent memory CD4 cells from cytotoxic intraepithelial memory populations. It also flags the 2026 single-cell study's small four-donor cohort and its different Treg definition relative to Cook et al. 2017.

## Latest research update: transient intervention and infectious tolerance

Added four seed records (LIT-0042–0045) covering IL-10-engineered tolerogenic dendritic cells, transient mRNA TCR engineering of Tregs, transient CAR-Treg tolerance in mice, and human in-vitro infectious tolerance. The new synthesis asks whether a temporary antigen-specific intervention can recruit endogenous Tr1/Treg and tolerogenic APC circuits that maintain regulation after the engineered signal disappears. This is a promising mechanistic hypothesis, not a demonstrated celiac therapy.

## Next three priorities

1. **Test true reprogramming:** track individual gluten-specific memory clonotypes through IL-10/tolerogenic APC conditions and determine whether they acquire stable, functional Tr1 identity rather than transient hyporesponsiveness.
2. **Bridge the IL-15 gap:** test whether reprogrammed cells suppress original and fresh gluten-specific responders under IL-15-conditioned conditions.
3. **Prove durability and tissue protection:** after withdrawal of the tolerizing signal, assess lineage stability, epithelial protection, HLA/epitope breadth, cytotoxic IEL pathways, and preservation of unrelated immune responses.

## Key risks and guardrails

- Require citations and verify claims against source documents.
- Distinguish human clinical evidence from human ex-vivo, in-vitro, animal, and theoretical evidence.
- Verify trial status/results against registry records and primary publications.
- Do not infer durable tolerance from short-term biomarkers or histology.
- Distinguish antigen-specific memory CD4 cells from tissue-resident cytotoxic populations.
- No gluten exposure, treatment changes, or self-experimentation is recommended by this project.

## Milestone 1 exit criteria

- A curated and deduplicated initial literature set with source metadata.
- A structured map of major disease mechanisms and HLA/epitope coverage.
- A treatment and clinical-trial landscape with evidence quality noted.
- A prioritized list of unanswered questions.
- A small set of falsifiable hypotheses, each with supporting evidence, counterevidence, and proposed tests.

**Important:** No scientific discovery, treatment efficacy, or cure has been established by this project. This status page tracks research activity, not clinical progress.


## Latest research update — clinical translation of IL-15 blockade

Added LIT-0063–0067 and `research/il15-blockade-clinical-translation.md`. The clinical record is now more decisive: AMG 714 missed its primary histology endpoint in a gluten-challenge phase 2a study and missed its primary aberrant-IEL endpoint in RCD-II; the larger 24-week PRV-015 PROACTIVE phase 2b study also missed its primary abdominal-symptom endpoint at all three doses. The PROACTIVE registry clarifies that 388 participants entered run-in but 226 were randomized. Secondary IEL trends were not statistically significant.

This does not invalidate IL-15 biology. It downgrades the expectation that systemic IL-15-only neutralization is sufficient as a stand-alone celiac treatment. Human ex-vivo work with BNZ-2 supports cooperative IL-15/IL-21 activation of cytotoxic IELs and selective dual blockade while sparing IL-2, but this is not clinical efficacy. Teva's TEV-53408 is a newer anti-IL-15 phase 2a trial; results remain pending.

**Revised priority:** investigate tissue target engagement and patient stratification, and compare IL-15-only versus IL-15/IL-21 modulation in human tissue models. Treat membrane-associated IL-15 access, cytokine redundancy and RCD-II clone-autonomous JAK/STAT signaling as testable explanations—not established causes of prior trial failure.


## Latest research update — epithelial antigen presentation and cytotoxic IEL feedback

Added LIT-0068–0069 and `research/enterocyte-antigen-presentation-and-iel-feedback.md`. Rahmani et al. (2024) show that HLA-DQ2.5-expressing intestinal epithelial models can present gluten and activate CD4+ T cells, with IFN-gamma increasing epithelial MHC-II. Johnson et al. (2026) report TCR proximity to enterocyte HLA-E/HLA-B, a villous IFN-gamma/chemokine program, and a candidate antigen-dependent IEL feedback loop. The 2026 study is early human-tissue evidence: the single-cell discovery set included four celiac donors and two controls, TCR antigen specificity was not determined, and proximity-ligation does not prove gliadin dependence or functional killing. The new working model treats enterocytes as potential antigen-presenting and feedback-amplifying partners, not passive targets. Key next experiments are peptide identification, functional TCR reconstruction, and tests of whether antigen-specific regulatory cells can suppress IEL activation downstream of epithelial presentation.


## Literature refinement — prior class-I-restricted gliadin-specific CD8 evidence

Added LIT-0070–0071. Gianfrani et al. (2003) identified an HLA-A2-restricted A-gliadin CD8 epitope with IFN-gamma and cytotoxic responses. Mazzarella et al. (2008) added ex-vivo organ-culture and epithelial-cell-line evidence linking peptide-HLA-A2 presentation to CD8 activation and epithelial apoptosis-associated readouts. This corrects the novelty framing for the 2026 Johnson et al. paper: the older studies already demonstrated class-I-restricted gliadin-specific CD8 responses in an HLA-A2 subset. The 2026 advance is the in-situ spatial observation of IEL TCR proximity to enterocyte HLA-E/HLA-B and the proposed IFN-gamma/chemokine feedback circuit. The 2026 study does not identify the peptides or prove those particular interactions are gliadin-dependent. The updated note distinguishes these evidence streams and emphasizes HLA-A2 subset limits.


A key interpretive guardrail has been added: older HLA-A2 gliadin-specific CD8 studies do not establish that all cytotoxic IELs are gluten-specific or identical to the populations in the 2026 spatial study. H62 now explicitly treats gluten-specific class-I-restricted CD8 cells as a potential subset and calls for paired TCR/antigen-specificity mapping.


## Antigen-specificity synthesis — heterogeneous IEL model

Added LIT-0072–0074. Picascia et al. (2017) expands evidence for gliadin-reactive CD8 responses restricted by HLA-A1/B8. Risnes et al. (2021) provides counterevidence to assuming all challenge-expanded CD8/gamma-delta IEL clonotypes directly recognize gluten: in five paired TCR-sequenced subjects, expanded/shared clonotypes were diverse without discernible common motifs. Kornberg et al. (2023) describes persistent natural-memory NKR+ IELs that can rapidly acquire cytotoxic natural-effector phenotypes in parallel with gluten-specific CD4 activation. The integrated model is heterogeneous: some class-I-restricted CD8 cells can recognize gliadin, while many IELs may be mobilized/reprogrammed as inflammatory bystanders. Direct TCR recognition and cytokine/NK-receptor licensing may coexist. Added H63–H65 and a cell identity→antigen→function→location experimental priority. Literature database now has 84 records.


## Latest research update — durable regulatory memory and Tr1 reprogramming

Added LIT-0075–0077 and `research/durable-reprogramming-of-gluten-specific-memory.md`. Passerini et al. (2024) adds human celiac evidence for gliadin-specific IL-10 responses, IL-10/TGF-beta-dependent restraint of intestinal gliadin-reactive T cells, DC-10 enrichment in potential-CD mucosa, and Tr1 accumulation on a gluten-free diet. Chen et al. (2021) demonstrates human alloantigen-specific Tr1 cell products can suppress through IL-10, CTLA-4 and PD-1/PD-L1 and remain detectable after transfer for up to one year. Solé and Santamaria (2021) review pMHCII nanoparticle models that reprogram antigen-experienced autoreactive CD4 cells into Tr1-like populations, with persistence after withdrawal in selected mouse systems.

**Critical gap:** none of these demonstrates conversion of known pathogenic gluten-specific memory clonotypes into durable regulatory cells in human celiac disease. Hyporesponsiveness, exhaustion, selection of pre-existing Tr1 cells and true lineage/function conversion must be experimentally separated. The new note proposes a staged research program: baseline tetramer/TCR lineage mapping; tolerogenic induction; signal withdrawal and rest; antigen rechallenge under inflammatory conditions; functional suppression assays; epithelial/organoid protection; then HLA-appropriate in-vivo persistence studies.

**Updated working priority:** test whether antigen-specific regulatory memory can be installed transiently and maintained endogenously, while retaining a parallel engineered-Tr1/eTreg comparator. Success requires persistent suppressive function and tissue protection, not marker expression alone. The literature database now has 77 records.


## Latest refinement — human Tr1 multiomics and pMHCII regulatory-network durability

Added LIT-0078–0080. Cepika et al. (2026) provides a human Tr1 multiomic/functional-genomics reference, identifying IRF4, BATF and MAF as important regulators while emphasizing overlap between Tr1 and other activated CD4 states. Clemente-Casares et al. (2016) demonstrates pMHCII-nanoparticle reprogramming of disease-primed autoreactive CD4 cells and recruitment of regulatory APC/B-cell networks in non-celiac autoimmune models. Umeshappa et al. (2019) adds a key durability caveat: in one liver-autoimmunity model, circulating cognate Tr1-like cells contracted substantially within 4–6 weeks after withdrawal, and intermittent retreatment restored them.

The updated interpretation is that antigen-experienced-cell reprogramming is strongly supported preclinically, but durable persistence is model- and tissue-dependent. The proposed celiac experiments now require multiomic identity plus direct suppressive function, lineage tracking, withdrawal kinetics, tissue localization, and assessment of secondary regulatory networks. Literature database now has 80 records.


## Latest research update — Tfh-to-Tr1 plasticity, B-cell regulatory networks, and tissue remodeling

Added LIT-0081–0084 and extended the durable-reprogramming note. Mayassi et al. (2019) demonstrates durable remodeling of a defined BTNL3/BTNL8-reactive gamma-delta IEL compartment after gluten withdrawal. FitzPatrick et al. (2025) provides a large single-cell/spatial atlas showing persistent immune-epithelial changes in treated celiac disease and spatial Tfh-like CD4/B-cell lymphoid aggregates. Solé et al. (2023) provides preclinical evidence that antigen-experienced Tfh cells can convert into Tr1 cells through a PRDM1/BLIMP1-dependent program. Richards et al. (2025) identifies candidate myeloid–fibroblast–epithelial signaling circuits associated with epithelial reprogramming.

**New synthesis:** the gluten-specific lymphoid circuit and the tissue effector/repair circuit should be treated as coupled but separable therapeutic compartments. A regulatory B-cell amplification loop is plausible from non-celiac pMHCII models but has not been demonstrated as a protective mechanism in human celiac disease. Likewise, persistent tissue remodeling does not automatically mean active disease or failed functional tolerance. The new endpoint hierarchy prioritizes protection from gluten-triggered epithelial injury with preserved unrelated immunity; normalization of every residual tissue signature is exploratory. Literature database now has 84 records.


## New computational workstream — public human celiac datasets

Created `data/EXTERNAL_DATASETS.md` to turn the literature findings into a reproducible analysis plan. Four public GEO series are prioritized: GSE252762 (Kornberg et al.; IEL single-cell/TCR/CITE-seq), GSE252545 (FitzPatrick et al.; single-cell and spatial atlas), GSE277276 (Richards et al.; large stromal/epithelial single-cell dataset), and GSE315138 (new 2026 active-versus-control scRNA-seq series, provisionally catalogued pending publication/metadata verification).

The first computational goal is not to train a predictive model. It is to reproduce published cell-state findings, harmonize donor-level cell annotations across studies, and test whether candidate Tfh-like/regulatory CD4, B-cell, IEL, epithelial and fibroblast signatures replicate independently. The plan explicitly guards against cell-level pseudoreplication and against claiming antigen specificity, suppressive function or causal cell conversion from scRNA-seq alone.


## New research update — human Tr1 reference dataset and analysis design

Cepika et al. (2026; LIT-0078) now provides a directly usable human Tr1 multiomic reference, including transcriptomic and chromatin-accessibility data, TCR profiling and CRISPR functional-genomics evidence. IRF4, BATF and MAF contribute to human Tr1 differentiation, phenotype and function. The study also explicitly warns that Tr1 signatures overlap activated TH1, Tfh, Tph and other CD4 states; predicted Tr1-like tissue clusters require functional validation.

Added `research/human-tr1-reference-and-celiac-tfh-comparison.md` and expanded the public-data roadmap. The direct GEO reference is GSE261033; GSE333877 is the umbrella/superseries and must not be counted as an independent cohort. The comparison will test whether a subset of celiac Tfh-like CD4 cells shares a multi-gene Tr1 program, using matched activated-CD4 comparators, donor-level statistics, chromatin evidence where available, and spatial context from the celiac atlas.

**Interpretation boundary:** signature overlap can prioritize a candidate state, but cannot prove gluten specificity, lineage conversion, suppressive function, or durable tolerance. No reanalysis of raw data is claimed yet.


## New research update — antigen-resolved gluten-specific CD4 states

Added LIT-0085 (Jones et al. 2026, Science Advances), a particularly valuable human study: 3,317 gluten-dextramer-positive CD4 cells from four DQ2.5+ celiac donors, with paired TCR alpha-beta, epitope identity and single-cell gene expression. The study found predominantly activated Th1-like cells, a small classical FOXP3+ Treg-like cluster (~2%), and a cytotoxic CD4 subset. Cell state was not rigidly determined by epitope specificity or TCR clonotype; donor identity explained substantial variation. Canonical Tfh markers were largely absent from circulating gluten-specific cells in this cohort.

Created research/antigen-resolved-gluten-specific-cd4-states.md and added the processed-data Zenodo DOI and raw SRA BioProject PRJNA1484625 to the dataset inventory. This creates a direct computational experiment: score the Cepika human Tr1 multiomic signature in confirmed gluten-specific cells, with donor-aware statistics and matched activated Th1, classical Treg and cytotoxic comparators.

**Important distinction:** the lack of circulating Tfh signature does not negate Tfh-like cells in intestinal spatial data; these are different compartments. The ~2% FOXP3+ Treg-like population is not automatically functional or Tr1, and cannot be compared directly with prior activation-assay percentages without harmonized definitions. No reanalysis has yet been run.

Literature database now contains 85 records. Next milestone: obtain the processed Zenodo dataset and inspect its data structure, then build a reproducible analysis notebook/script.


## Computational infrastructure

Added a metadata-first Zenodo inspection utility at analysis/inspect_zenodo_record.py, a minimal requirements file, and analysis/README.md. The utility lists deposited filenames, sizes and checksums before any download; downloads require an explicit flag and can be limited to selected exact file keys. This is intentionally a discovery step because the deposited file layout must be inspected before choosing a parser. The script has not been run against Zenodo in this environment, and no dataset has been downloaded or reanalyzed.


## Latest research update — human Tr1 signature specification

Refined the Cepika et al. 2026 reference before coding the cross-study analysis. The paper reports 68 commonly up-regulated and 13 commonly down-regulated genes shared between its single-cell and bulk comparisons, then expands the negative classifier with eight canonical lineage-exclusion markers (FOXP3, IKZF2, RORC, IL23R, CCR6, BCL6, CXCR5 and GATA3). The exact Table S12 gene list still needs to be extracted; the project will not reconstruct it from partial marker descriptions.

Created `research/human-tr1-signature-provenance-and-scoring-plan.md`. It specifies source provenance, separate positive/negative and biological component scores, activation/IFN/cytotoxic sensitivity analyses, donor-level replication, and orthogonal functional validation. This is a more defensible approach than treating IL10, LAG3, CTLA4 or transcription-factor expression as proof of Tr1 identity.

**Correction to the preceding research note:** the core shared DEG count is 81 (68 + 13), not 73. The expanded classifier adds the eight named lineage-exclusion genes, subject to exact Table S12 verification. No data have yet been downloaded or scored.


## Latest research refinement — Tr1 signature versions and cytotoxic overlap

A closer reading of Cepika et al. 2026 distinguishes three analysis objects: (1) 90 genes up-regulated in the initial single-cell Tr1 cluster (Table S5); (2) a cross-platform core of 68 up- and 13 down-regulated genes shared between single-cell and prior bulk RNA-seq (Table S12); and (3) an expanded ScType classifier that adds eight canonical CD4-lineage exclusion markers to the negative side. These must be extracted and stored separately; the exact gene lists and any overlaps remain to be checked against the supplement.

A second important refinement is that Tr1 cells are not simply non-cytotoxic. They can express IFNG and granzymes. In the paper's direct comparison, conventional TH1 cells were relatively enriched for GZMH, FCRL6, FGFBP2, NKG7 and PRF1, whereas Tr1 cells were relatively enriched for LAG3, LGMN, CTLA4, FURIN and MAF. IRF4, BATF, VDR and TOX2 also overlap with activated Treg-like states. The celiac analysis will therefore treat cytotoxicity and activation as graded modules, not binary exclusion rules.

Updated `research/human-tr1-signature-provenance-and-scoring-plan.md` with these distinctions. The next step remains extraction of exact supplement tables and inspection of the Jones processed-data schema; no data have been downloaded or reanalyzed.


## Additional reference-dataset caveat — GSE261033

GEO's 28-sample count includes multiple assay modalities and in-vitro time points, not 28 independent donors. The key in-vivo peripheral-blood multiome reference is limited to two healthy donors and one patient nine months after T-allo10 infusion/allo-HSCT, with one healthy donor excluded as a flow-cytometry outlier. This is a mechanistic human Tr1 reference, not a population-scale atlas. The alloantigen/transplant context is not equivalent to gluten-specific memory or the celiac intestinal environment. These limits are now explicit in the Tr1 scoring specification.

## Latest research refinement — Tr1 supplement located; candidate cluster is mixed

Located the official Cepika et al. 2026 supplementary-materials section. It links the 8.8 MB supplement PDF and a 239.4 KB Data S1/S2 ZIP, which is the authoritative target for exact Table S5/Table S12 gene extraction. The files have been located but the gene tables have **not yet been extracted or independently verified**; no scoring code or celiac-data analysis is claimed.

A key interpretive refinement comes from the paper itself: its candidate in-vivo single-cell cluster C8 was labelled **"Cytotoxic/Tr1"**, because it could contain a mixture of Tr1 and cytotoxic/Th1 cells. Tr1-associated marker expression was heterogeneous within the cluster. This directly supports our conservative reporting rule: a signature score identifies a candidate Tr1-like program, not a functional Tr1 cell. The celiac comparison must retain separate regulatory, lineage-exclusion, activation and cytotoxic modules, and donor-level replication.

Updated the Tr1 scoring specification and public-dataset inventory with the supplement links, assay-level data architecture and mixed-cluster caveat. Next: extract exact source tables, verify overlap among the 13 negative core genes and eight added lineage-exclusion markers, then inspect the Jones Zenodo file schema before coding.

## Dataset architecture correction — Cepika Tr1 reference spans three GEO subseries

Corrected the public-data roadmap after resolving the umbrella BioProject. GSE333877 contains three subseries: GSE333496 bulk RNA-seq (11 samples), GSE333876 bulk ATAC-seq (33 samples), and GSE261033 scMultiome (28 assay samples). The RNA/ATAC component includes in-vitro T-allo10/Tr1 and control populations generated across five healthy donor pairs; the scMultiome component includes selected in-vivo samples and differentiation time points. These sample counts are assay counts, not independent donor counts, and GSE333877 is not an independent cohort.

This changes the computational priority: reproduce the bulk RNA signature and donor structure first, examine chromatin accessibility as an orthogonal regulatory layer second, use scMultiome to understand heterogeneity third, and only then score the locked program in antigen-resolved gluten-specific celiac cells. ATAC accessibility supports regulatory plausibility but does not prove stable lineage or suppressive function.

The Jones et al. paper confirms the Zenodo processed GEX/TCR data and code deposit (DOI 10.5281/zenodo.20721145), but the exact Zenodo file inventory remains uninspected. No file schema, download or reanalysis is claimed.

## Latest mechanistic refinement — TCR specificity and regulatory state are distinct axes

A deeper read of Jones et al. 2026 clarifies that the study identifies CDR3 motifs associated with DQ2.5-gliadin epitope recognition and cross-reactivity, while TCR-defined clusters span multiple transcriptional clusters without a strong preferred cell state. This supports a two-axis model: TCR sequence determines antigen recognition; cellular context and regulatory programming shape effector versus regulatory state. A gluten-specific TCR does not itself make a cell regulatory, and a Tr1-like expression program does not establish gluten specificity.

Added H80 to the hypothesis set and expanded the computational plan to analyze paired TCR/epitope recognition separately from cell-state scoring, using donor-aware statistics. The study also identifies classical FOXP3-associated Treg-like and EOMES/GZMK/GZMA cytotoxic CD4 populations across epitope groups; neither RNA-defined cluster alone proves durable suppressive function.



## Latest mechanistic refinement — Tr1 cytotoxic suppression and state heterogeneity

A closer read of Cepika et al. 2026 adds a major design constraint: bona fide human Tr1 cells can express IFN-gamma, perforin and granzymes, and their suppression can include killing myeloid antigen-presenting cells. The study confirmed granzyme B protein and cytotoxic-granule release in its antigen-induced Tr1 system. Cytotoxicity therefore cannot be treated as a blanket exclusion criterion. For celiac therapy, the critical distinction is target: APC-directed killing may reduce pathogenic antigen presentation, whereas epithelial injury would be harmful. The project now separates regulatory scoring, cytotoxic programs and target-resolved functional outcomes.

The in-vitro Tr1 population also contained a resting-like Tr1-A and a more activated Tr1-B state; the latter showed higher LAG3, CTLA4, DUSP4/DUSP5 and JUNB. RNA-velocity suggested a resting-to-activated direction but did not prove lineage conversion. Bulk ATAC-seq identified 881 significantly accessible peaks in Tr1 cells versus controls, with AP-1, MAF, IRF and T-box motif enrichment and prominent IRF4/BHLHE40 footprints. Chromatin accessibility is supportive, not proof of durable identity.

Created `research/cepika-human-tr1-mechanistic-refinements.md` and updated the Tr1 scoring plan and public dataset inventory. Exact Table S5/S12 gene lists remain unextracted; no classifier or celiac-data reanalysis is claimed.

## Functional division of labor among Tr1 regulators

Cepika et al. 2026 human CRISPR experiments show that IRF4, BATF and MAF have distinct, non-interchangeable effects. IRF4 knockout reduced Tr1 frequency, LAG3/CTLA-4 and responder-T-cell suppression (with reduced overall culture expansion also noted). BATF knockout impaired granzyme B but did not significantly reduce Tr1 differentiation. MAF knockout reduced IL-10 but did not significantly change Tr1 frequency or the suppression assay used. Transient MAF CRISPRa increased IL-10 and Tr1 yield in vitro. These are alloantigen/DC-10 culture results, not celiac-specific evidence or proof of durable tolerance.

A key counterexample to marker-driven engineering: BHLHE40 is enriched in the Tr1 reference, but earlier human work found it can repress IL-10 and increase IFN-gamma; it was dispensable for Tr1 differentiation. The project now treats transcription-factor expression, activity, necessity and functional outcome as separate concepts. See research/human-tr1-functional-regulator-division-of-labor.md.

## Human Tr1 persistence: 300-day evidence, with important limits

Cepika et al. 2026 report longitudinal peripheral-blood CD4 analyses at days 35, 90 and 300 after Tr1-enriched T-allo10 infusion plus allogeneic HSCT. ATAC-seq motif-based digital cytometry correlated with flow-cytometric Tr1 frequencies and supported earlier TCR-clonotype tracking indicating persistence up to 300 days. A separate single-cell multiome sample identified a Tr1-signature-enriched population nine months after treatment in one patient. This is meaningful human evidence of cell and molecular-program persistence in an allo-HSCT setting, not proof of durable functional gluten tolerance.

The project now explicitly distinguishes cell persistence, molecular/phenotypic persistence, functional persistence and durable host tolerance. Ex-vivo circulating Tr1 cells have lower expression of many TCR-inducible genes than strongly activated in-vitro Tr1 cells, so a resting regulatory-memory state may not continuously express maximal IL10/CTLA4/checkpoint markers. The nine-month single-cell cluster was labelled Cytotoxic/Tr1 because it may contain mixed Tr1 and cytotoxic/Th1 cells. See research/human-tr1-persistence-and-durability-evidence.md.

## Latest research update — IL-10R feedback as a Tr1 maintenance mechanism

Added research/human-tr1-il10r-feedback-and-maintenance.md. Brockmann et al. 2017 found that IL-10R signaling is dispensable for initial Tr1-like phenotype acquisition in mouse experiments but is needed to maintain IL-10 production and in-vivo suppressive function. After transfer, approximately 45% of wild-type versus 10% of IL-10R-impaired Tr1 cells still expressed IL-10 at five weeks. IL-10R/p38 signaling sustained IL-10 production; blockade of IL-10R also reduced IL-10 output from mature human Tr1 cells in vitro. The long-term disease-control evidence is in mice, not celiac patients.

This makes the maintenance question more concrete: durable Tr1 activity may require both chromatin competence and ongoing cytokine feedback, rather than a fully autonomous epigenetic state. Human celiac studies independently show gliadin-specific Tr1 clones in treated mucosa that suppress pathogenic clones ex vivo, and IL-10-induced long-term hyporesponsiveness of mucosal gliadin-reactive lines. Neither establishes IL-10R-dependent maintenance in celiac disease. A 2024 mouse TFH-to-Tr1 study adds an epigenetic-priming mechanism, but is not human celiac evidence.


## Latest research update — IL-10 regulatory networks across celiac disease stages

Added LIT-0086 (Passerini et al. 2024) and `research/il10-regulatory-networks-across-celiac-stages.md`. This human observational/ex-vivo study compares potential celiac disease, active villous-atrophy disease and treated disease. Potential celiac mucosa showed enrichment of IL-10-producing DC-10 cells; combined IL-10/TGF-beta blockade increased IFN-gamma responses in gliadin-stimulated intestinal T-cell lines. Tr1 cells were relatively enriched in treated mucosa compared with active disease, yet gluten-specific recall can still occur after gluten withdrawal.

**Key interpretation:** regulatory-cell presence or relative abundance is not equivalent to functional tolerance. Potential celiac disease offers a natural human setting in which tolerogenic APCs may help contain an existing gluten-reactive response, but the observational/ex-vivo data do not prove DC-10 causality. Relative Tr1 enrichment after gluten withdrawal may partly reflect contraction of effector populations. The research model now treats antigen-specific Tr1 cells, tolerogenic APCs, IL-10 maintenance signals and tissue context as interacting but separately testable components. Literature database currently has 79 populated record IDs, with the highest ID LIT-0087; IDs are not a count.


## Latest research update — reference dataset hierarchy and signature validation

Resolved the Cepika et al. 2026 Tr1 reference as three assay subseries under GSE333877: GSE333496 bulk RNA-seq (11 assay samples), GSE333876 bulk ATAC-seq (33 assay samples), and GSE261033 scMultiome (28 assay samples). The bulk RNA/ATAC components include in-vitro Tr1/control material from five healthy donor pairs; the scMultiome series includes in-vitro time points and a small selected in-vivo cohort. Assay sample counts must not be interpreted as independent donor counts. The analysis sequence is now bulk RNA donor-aware reproduction, orthogonal ATAC review, scMultiome heterogeneity, then signature scoring in the Jones antigen-resolved celiac dataset.

The official Cepika supplement PDF and Data S1/S2 ZIP have been located. Exact Table S5/Table S12 gene lists remain unextracted; no source-faithful classifier has been implemented. The paper itself labels its in-vivo candidate cluster Cytotoxic/Tr1 because it may contain a mixture of Tr1 and cytotoxic/Th1 cells. This supports the project's conservative candidate-state terminology and separate regulatory, lineage-exclusion, activation and cytotoxic modules.

The Jones et al. paper confirms that the Zenodo deposit contains processed single-cell gene-expression/TCR data and analysis code, and that raw reads are in SRA PRJNA1484625. The Zenodo file inventory has not yet been retrieved, so data parsing and reanalysis remain pending.


## Literature inventory count correction

A direct count of record-ID rows in `literature/seed_literature.csv` finds 79 populated records, with the highest identifier LIT-0087. The identifier sequence contains gaps, so the highest ID must not be reported as the number of records. The earlier status statements describing 85 or 86 records were incorrect and have been corrected here. A separate CSV syntax/round-trip validation is still advisable before using the file as a programmatic database.


## Latest research update — HLA confounding in naïve TCR repertoire analysis

Added LIT-0087 (Officer et al. 2026) and `research/naive-airr-hla-confounding.md`. The study found that naïve CD4 TCR repertoire models could moderately classify celiac disease versus controls, but the signal was largely explained by HLA-DQ2.5 enrichment; TCR V-gene frequencies themselves predicted HLA-DQ2.5 status with high accuracy, and diagnosis classification disappeared after controlling for HLA. Naïve BCR repertoires did not classify disease in the tested datasets. This is not a tolerance study, but it reinforces a key analysis rule: HLA genotype, antigen specificity, donor identity and cell state must remain separate variables. The TCR/BCR cohort data are controlled-access EGA records, so they are not assumed to be available for direct reanalysis.


The count correction above now includes LIT-0087; the literature CSV contains 79 populated record-ID rows (highest identifier LIT-0087). Earlier 63-record wording was superseded by the new addition.


## Final literature row-count verification

The CSV contains 79 unique populated literature records, with identifiers LIT-0001 through LIT-0087 except LIT-0014–LIT-0021. Earlier 63/64 counts resulted from counting only unquoted ID fields; the file uses both quoted and unquoted ID styles. The corrected count includes both. The CSV should still receive a formal parser round-trip check before downstream automated ingestion.


## Latest research update — Tr1 signature and functional modules

Added `research/human-tr1-signature-and-functional-modules.md` with the published 68-up/13-down Tr1 signature architecture, eight additional lineage-exclusion genes, the precise limitations of the GSE261033 in-vivo sample, and the distinct CRISPR phenotypes of IRF4, BATF and MAF. The in-vivo sample is one patient at nine months after both T-allo10 infusion and allo-HSCT; it cannot isolate persistence attributable to the infused cells. The authors themselves label the candidate cluster Cytotoxic/Tr1 because it may mix Tr1 with cytotoxic/Th1 cells.

The planned celiac scoring framework now separates positive Tr1, core negative signature, added lineage exclusion, activation/inflammation and cytotoxicity. The exact Table S12 gene membership remains pending official supplement extraction; no classifier has yet been implemented.


## Latest data-discovery update — Passerini et al. supporting dataset

Identified a public supporting-data deposit indexed by the NLM Dataset Catalog for Passerini et al. 2024 (LIT-0086), dataset URI `nhzr85fts6` at https://ordr.hsr.it/datasets/nhzr85fts6. The catalog describes clinical and immunological data used in the paper and a `raw_data_description` file mapping raw values to figures/tables. Added it to the external dataset inventory as a high-priority human data target. File inventory, schema and raw data have not yet been retrieved or analyzed.

## Latest research update — anti-IL-15 clinical proof-of-concept and public dataset inventory (2026-12-08)

Added LIT-0088 and research/tev53408-anti-il15-phase2a-results.md. The November 2026 International Celiac Disease Symposium abstract reports that a single dose of TEV-53408 attenuated gluten-induced villous injury during a six-week, 3 g/day gluten challenge: week-8 Vh:Cd LS mean change -0.43 versus -0.88 with placebo (mITT 20 vs 23; treatment difference 0.45, 95% CI 0.06–0.84; p<0.05). IEL density and exploratory inflammatory markers also favored treatment. This is meaningful human clinical evidence for the drug's ability to protect tissue during short-term gluten exposure, but it does not establish tolerance, memory-cell reprogramming, or protection after drug washout. The study is small, the primary analysis is based on 43 completers, and full peer-reviewed results and longer-term follow-up remain pending. This positive result should update—but not erase—the earlier mixed anti-IL-15 clinical record.

The Passerini et al. 2024 public supporting-data deposit has now been verified at the file-inventory level: 18 figure-linked CSVs and one RTF raw-data description are available under a CC BY 4.0 deposit. No raw values have yet been downloaded or analyzed. The next data step is to obtain and read the RTF dictionary before interpreting the figure files.

The literature database now contains 80 populated records (highest ID LIT-0088).

## Clinical translation update — ICDS 2026 trial readouts

Added LIT-0089–0091 and research/clinical-trial-landscape-icds-2026.md. Three additional results sharpen the distinction between tissue protection and immune tolerance:

- Ritlecitinib (JAK3/TEC inhibitor): in a 21-day 10 g/day gluten challenge, the abstract reports less Vh:Cd decline and no rise in IEL counts relative to placebo, but no significant patient-reported symptom difference.
- FB102 (anti-CD122): sponsor-reported Phase 2 primary endpoint success in 126 adults during an eight-week gluten challenge (Vh:Cd, p=0.0176), with IEL, VCIEL and symptom measures directionally supportive. Detailed results are pending. CD122 is shared by IL-2 and IL-15 receptor signaling; the sponsor Treg-sparing claim needs independent validation.
- ZED1227 (TG2 inhibitor): the 397-participant Phase 2b trial in symptomatic patients on a GFD missed its combined histology-plus-symptom primary endpoint. The 50 mg once-daily arm had a histologic signal, but symptom differences versus placebo were not significant.

Together with TEV-53408, these data suggest several ways to interrupt the pathway from gluten recognition to mucosal injury. They do not show that gluten-specific memory has been tolerized or that protection persists after treatment ends. A recurring design lesson is that histologic benefit and patient-reported benefit can diverge, especially across challenge trials versus symptomatic GFD cohorts.

The literature database now contains 83 populated records (highest ID LIT-0091).


## Latest research update — clinical protection versus antigen-specific tolerance

Added `research/clinical-protection-versus-antigen-specific-tolerance.md`. The 2026 TEV-53408, ritlecitinib and FB102 challenge-trial readouts support short-term tissue protection through different intervention points, but do not establish durable antigen-specific tolerance. Their challenge regimens and populations differ substantially, so effect sizes cannot be ranked across trials. The new note separates tissue protection, reduced gluten-specific recall, active regulation, lineage stability, durability and preserved unrelated immunity. It also identifies direct pharmacodynamic tests needed to validate FB102's proposed Treg-sparing CD122 mechanism. The literature database currently contains 83 populated records through LIT-0091.


## Latest research update — Passerini supporting-data inventory

Verified the Passerini et al. 2024 San Raffaele dataset metadata (DOI 10.17632/nhzr85fts6.1): 18 figure-linked CSV files and a `Raw data description.rtf` guide, CC BY 4.0. Created `research/passerini-2024-supporting-dataset-inventory.md` with the complete indexed file list and an extraction/reanalysis plan. Repository metadata is available, but raw bytes were not retrievable in this environment; no download or reanalysis is claimed. The literature database contains 83 populated records through LIT-0091.


## Latest research update — Tr1 cytotoxicity is target-dependent

Refined `research/human-tr1-signature-and-functional-modules.md` using the full Cepika et al. 2026 article. Human Tr1 cells can express granzymes and degranulate; the authors describe suppression that can include killing myeloid APCs required for effector T-cell activation. Therefore cytotoxic transcripts are not blanket evidence against Tr1 identity. The project now separates Tr1 regulatory function, cytotoxic machinery, IFN/inflammatory activation and epithelial injury. A celiac-specific hypothesis is that gluten-specific Tr1 cells could suppress pathogenic recall by targeting gliadin-presenting APCs, but this has not been demonstrated in celiac mucosa. Future experiments must distinguish APC-directed regulatory cytotoxicity from IEL-mediated epithelial injury.


## Latest mechanistic refinement — epithelial antigen presentation and Tr1 target safety (2026-12-08)

Added a celiac-specific safety refinement to `research/human-tr1-signature-and-functional-modules.md`. Rahmani et al. (2024) show that HLA-DQ2.5+ intestinal epithelial models can present gluten and activate CD4 cells, with IFN-gamma increasing epithelial MHC-II. Johnson et al. (2026) separately report IFN-gamma-associated enterocyte HLA changes and IEL TCR proximity to HLA-E/HLA-B, not HLA-DR. These are distinct class-II/CD4 and class-I/HLA-E/IEL observations. The Cepika Tr1 APC-killing mechanism comes from an alloantigen system and cannot be assumed to be restricted to professional APCs in celiac tissue. The revised test matrix includes myeloid APCs, B cells and IFN-gamma-conditioned epithelial cells, with cognate/irrelevant peptide, HLA-DQ blockade and antigen-free controls. No celiac-specific Tr1/epithelial killing result is claimed.


## Latest data-access update — Passerini API route mapped (2026-12-08)

Expanded `research/passerini-2024-supporting-dataset-inventory.md` with the repository's current Digital Commons Data API routes. The API documentation records a migration to `api.data.mendeley.com` on 1 October 2024 and OpenID Connect/OAuth 2.0 authentication; it also provides an open OAI-PMH metadata-harvesting endpoint at `https://data.mendeley.com/oai`. The OAI route is a metadata path, not confirmed raw-file access. Live endpoint execution did not succeed in the available retrieval environment, so no file UUIDs, raw download URLs or data contents are claimed. The next attempt is to inspect the OAI-PMH record and determine whether it exposes stable file links; otherwise an authenticated API workflow or repository support may be required.


## Latest research update — Cepika Tr1 GEO accession audit (2026-12-08)

Resolved the Tr1 reference data hierarchy at accession level. The paper explicitly cites GSE261033 (scMultiome, 28 assay samples), while the broader umbrella is GSE333877 and groups GSE333496 bulk RNA-seq (11 samples), GSE333876 bulk ATAC-seq (33 samples), and GSE261033 scMultiome. The umbrella is associated with BioProject PRJNA1473142; its assay subprojects include PRJNA1471185, PRJNA1473148 and PRJNA1084855. NCBI reports ~8.466 GB of GEO supplementary files across the umbrella. These are assay-sample counts, not biological donor counts. This clarifies that the paper-cited GSE261033 is not the entire dataset.

The article text verifies the 68-up/13-down core signature and names eight added lineage-exclusion genes, but the exact Table S12 rows remain unextracted. The official supplementary PDF and Data S1/S2 ZIP are linked from PMC but browser retrieval currently encounters an access challenge. No gene list has been reconstructed and no GEO data have been downloaded or reanalyzed. The next practical target is processed bulk RNA/ATAC data, not raw sequencing reads.


## Additional reference identified — independent ex-vivo human Tr1 dataset (2026-12-08)

Identified GEO GSE169761 (Uyeda et al., PMID 34305917), bulk RNA-seq of ex-vivo sorted peripheral-blood CD4 memory Tr1 (CD49b+LAG3+) versus non-Tr1 memory cells from three healthy donors. This offers an independent test of whether Cepika-derived Tr1 signature modules generalize beyond alloantigen/DC-10 culture. It is small and its sorting definition partly uses CD49b/LAG3, so it is a secondary validation set, not a gold standard or tuning set. The analysis plan now prioritizes Cepika GSE333496 for expression-signature reproduction, GSE333876 for paired donor ATAC support, GSE261033 for cell-state heterogeneity, GSE169761 for independent ex-vivo generalization, and Jones et al. for the locked celiac target analysis. The five donor-matched in-vitro groups in GSE333876 should be analyzed with paired donor contrasts, not as independent libraries.


## Latest research update — interpreting discordant gluten-specific Treg estimates (2026-12-08)

Created `research/gluten-specific-treg-assay-discrepancy.md` to reconcile, without forcing a false resolution, two human studies: Cook et al. (2017) reported that ~80% of circulating gluten-responsive CD4 cells captured by an activation-induced OX40/CD25 assay were FOXP3+CD39+ Treg-like cells; Jones et al. (2026) found a ~2% classical FOXP3+ Treg-like cluster among directly dextramer-sorted gluten-specific CD4 cells. The studies use different selection gates and denominators. Cook also reported reduced suppressive function after short in-vitro expansion, while Jones did not functionally test suppression. The note keeps conventional FOXP3+ Tregs separate from FOXP3-independent Tr1 cells and identifies a matched-sample, paired-assay experiment as the cleanest way to resolve the discrepancy. Neither study establishes durable tolerance.


## Latest research update — stronger validation of gluten-specific FOXP3+ Tregs (2026-12-08)

Added LIT-0092 (Cook et al. 2020) and refined `research/gluten-specific-treg-assay-discrepancy.md`. The 2020 follow-up reports that the OX40/CD25/CD39 gate was >80% enriched for CD25-high/CD127-low/FOXP3+ Tregs and that >85% of gluten-specific gated cells originated from peripheral FOXP3+ Tregs; it also found an oligoclonal TCR-beta repertoire in three celiac donors. This makes it inappropriate to dismiss Cook et al. 2017 as CD39-only misclassification. Conversely, Jones et al. 2026 detected ENTPD1/CD39 transcript in a TH1-like cluster, showing transcript-level CD39 alone is not a Treg identifier. The ~80% versus ~2% estimates remain unresolved because assay gates, denominators and measurement layers differ. Literature set now contains 84 populated records (highest ID: LIT-0092).

## Latest research update — official Cepika Table S12 extracted (2026-12-08)

The official Data S1/S2 archive was uploaded to the repository in commit `7433b8b`. I extracted the Excel workbook `aec6358_data_s1.xlsx`, worksheet **Table S12**, and verified the exact source lists: **68 core Tr1-upregulated genes, 13 core Tr1-downregulated genes, and eight added lineage-exclusion genes**. The 13 downregulated genes and eight exclusions have no overlap, giving 21 unique negative-set genes. The source-faithful list is now stored in `research/cepika-2026-table-s12-locked-signature.csv`, with extraction notes in `research/cepika-2026-table-s12-extraction.md`.

This supersedes earlier statements that exact Table S12 membership was still unavailable. The 68-gene positive list includes `IFNG`, `IL21`, `CSF2`, `GZMA` and `CST7` as well as regulatory-associated genes. Cytokine/interferon and cytotoxic expression must therefore be scored as separate functional/state modules, not used as blanket Tr1 exclusion criteria. The eight lineage-exclusion genes remain separate from the 13 core-down genes. Table S5 remains a distinct single-cell DEG object and must not be conflated with Table S12.

**What is now complete:** exact Table S12 gene membership, directions and expanded-negative-set overlap audit. **What is not complete:** independent reproduction of the signature in GEO, extraction/analysis of Table S5, or scoring of the Jones gluten-specific cells. No functional tolerance or lineage conversion is inferred.

## Independent human Tr1 reference and GEO design audit (2026-12-08)

Verified GEO metadata for **GSE169761** (Uyeda et al., PMID 34305917): ex-vivo sorted CD49b+LAG3+ Tr1 and CD49b−LAG3− non-Tr1 memory CD4 cells from three healthy donors; 11 libraries; processed count file `GSE169761_all_stats_and_counts.txt.gz` (320.2 KB). This provides an independent ex-vivo reference for the locked Table S12 signature, but only three biological donors and marker-defined sorting. It is not a celiac model or functional gold standard. A donor-aware paired analysis is required; do not treat 11 libraries as 11 independent people. No count file has yet been downloaded or analyzed.

The GSE333496 GEO sample inventory is 11 libraries across three donors: three Tr1, three DN, three parental CD4 and two Teff libraries. The GSE333876 inventory is 33 ATAC libraries, including five donor-matched in-vitro groups plus separate longitudinal post-infusion samples and healthy controls. Keep these designs separate and use donor pairing where supported. Analysis details and limitations are documented in `research/independent-human-tr1-reference-GSE169761.md`.


## Latest research update — gluten-specific Tph state and Tr1 distinction (2026-12-08)

Added LIT-0093 (Christophersen 2026 review, *Scandinavian Journal of Immunology*, DOI 10.1111/sji.70178) and `research/gluten-specific-tph-state-and-tr1-reprogramming.md`. The review synthesizes human evidence that gluten-specific CD4 cells can adopt a PD-1+ CXCR5-low/negative peripheral-helper-like state with IL-21/CXCL13 and B-cell-help-associated features, and argues that this phenotype depends on persistent antigen exposure. This adds an important classifier caveat: Tph and Tr1 programs overlap in markers such as PD-1 and IL-21, and Table S12 itself includes PDCD1 and IL21 among Tr1-up genes. A Tr1-like score therefore cannot establish loss of B-cell-help function. The possibility of redirecting persistent gluten-specific Tph-like clonotypes toward durable suppressive Tr1 function is a testable hypothesis, not an established celiac mechanism. The proposed analysis now scores Tr1, Tph/B-cell-help, inflammatory/activation and cytotoxic axes separately and recommends paired suppression and B-cell-help functional assays.


## Research update — direct T–B collaboration and tolerance endpoints (2026-12-08)

Added LIT-0094 (Christophersen et al. 2022, phenotype-based isolation of gluten-reactive gut CD4 cells) and LIT-0095 (Lindstad et al. 2021, TG2-gluten complexes and linked T–B recognition). Added `research/celiac-tph-t-cell-b-cell-collaboration-and-tolerance-endpoints.md`.

The 2022 human biopsy study found gluten reactivity in 65.3% of T-cell clones isolated from tetramer-negative/Tphe-positive cells, versus 0% from tetramer-negative/Tphe-negative cells, showing that phenotypic enrichment can capture gluten-reactive cells missed by the tetramer gate. The 2021 mechanistic study used patient-derived T-cell clones alongside transgenic and transfectant systems to show how TG2-gluten complexes allow TG2- and DGP-specific B cells to receive help from gluten-specific CD4 cells. These studies sharpen the therapeutic endpoint: candidate regulatory cells should be tested not only for suppression of gluten-specific effector CD4 responses but also for interruption of linked TG2/DGP-specific B-cell activation, plasmablast differentiation and antibody output. Neither study establishes clinical tolerance or durable in-vivo regulation.

## Latest research update — antigen-experienced helper-cell reprogramming and B-cell regulation (2026-12-10)

Added LIT-0096–0101 and `research/antigen-specific-t-cell-reprogramming-and-b-cell-control.md`.

The new synthesis follows a promising but non-celiac-specific line of evidence. Clemente-Casares et al. (2016) showed that pMHCII nanoparticles can generate antigen-specific Tr1-like cells from disease-primed precursors in autoimmune mouse models. The proposed regulatory network includes suppression of antigen-loaded APCs and IL-21-dependent differentiation of cognate B cells into regulatory B cells. Solé et al. (2023) then provided mouse lineage evidence that Tfh and Tr1 states can share near-identical TCR clonotypes, with BLIMP1 required for the Tfh-to-Tr1 transition. Garnica et al. (2024) mapped epigenetic features that make Tfh cells poised for this transition. Garnica et al. (2025) reported a Foxp3-positive Tr1 subset emerging after treatment withdrawal, retaining precursor-associated clonotypes; persistence was followed for weeks, not years.

A separate mouse study (Gotot et al. 2012) found that Tregs can directly suppress autoreactive B cells through PD-1 ligands, including B-cell apoptosis. This is mechanistically distinct from inducing Bregs and may involve deletion rather than preserving B-cell memory. Added Høydahl et al. (2020) as a celiac-specific mechanistic anchor: patient-derived anti-TG2 BCR knock-in B cells were not intrinsically deleted or anergized and could produce antibodies when provided T-cell help.

**Updated working hypothesis:** rather than deleting all gluten-reactive memory, it may be possible to reprogram antigen-experienced helper clonotypes into stable antigen-specific regulators and interrupt the linked TG2/DGP B-cell-help circuit. The direct celiac evidence establishes the T–B interaction, but the reprogramming/Breg results come from other autoimmune models. In particular, mouse Tfh-to-Tr1 conversion must not be assumed to apply to human celiac Tph cells.

The next decisive experiment is an autologous celiac T–B/APC co-culture with gluten-specific CD4 cells, candidate Tr1-like cells, TG2/DGP-specific B cells and TG2–gluten complexes. It should measure T-cell helper function, B-cell activation/plasmablast differentiation/antibody output, Breg function, TCR clonotype persistence, and regulatory activity after washout. Mucosal epithelial safety and histologic protection remain separate endpoints.

The literature CSV now contains 93 unique populated records (highest ID LIT-0101). This count is based on record-ID rows, not the highest ID alone.

## Latest research update — IL-15 has a context-dependent relationship with Tr1 regulation (2026-12-10)

Added LIT-0102 (Bacchetta et al. 2002) and LIT-0103 (Brockmann et al. 2017), plus `research/il15-regulatory-cell-paradox-and-tr1-stability.md`.

The important correction is that IL-15 is not uniformly anti-regulatory. In defined human in-vitro cultures, IL-15 supported expansion of established Tr1 clones; the cells continued to secrete immunosuppressive cytokines. In human celiac studies, however, IL-15 made responder T cells resistant to regulatory suppression, with PI3K signaling implicated. This means a tissue can contain regulators that remain viable or even expand while the target effector cells resist their suppressive action.

A second maintenance requirement emerged: mature Tr1 cells need IL-10 receptor signaling to sustain IL-10 production and regulatory function. Brockmann et al. showed this in mouse in-vivo models and confirmed IL-10R dependence in human Tr1 cells in vitro. This suggests that initial Tr1 differentiation, expansion, and long-term suppressive function are separate endpoints.

The revised working model has two independent axes: **regulator-intrinsic stability** (IL-10R/p38/IL-10 feedback) and **responder susceptibility** (IL-15/PI3K-associated resistance). The priority experiment now independently conditions regulators and responders with IL-15, distinguishes soluble IL-15 from APC trans-presentation, washes cells before testing, and measures suppression after repeat stimulation. It should also test whether IL-15 blockade restores responder susceptibility without compromising Tr1 persistence or unrelated immune functions.

This does not establish that celiac patients need IL-15 blockade before tolerance induction. That sequence is a testable hypothesis only. TEV-53408's short-term tissue-protection result does not demonstrate generation or maintenance of gluten-specific Tr1 cells.

The literature CSV now contains 95 unique populated records (highest ID LIT-0103).
