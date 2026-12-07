# IL-15 Barrier and Regulatory T-Cell Stability

**Research update:** 2026-12-07  
**Scope:** Evidence that could determine whether antigen-specific Treg therapy can function durably in celiac disease.

## Executive summary

The research now points to two distinct vulnerabilities in a Treg-based strategy:

1. **Responder-cell resistance:** IL-15 can make conventional effector T cells harder for Tregs to suppress. This has been shown in human-cell experiments and, importantly, in celiac intestinal tissue-derived cocultures.
2. **Regulatory-cell instability:** Tregs themselves can lose FOXP3-associated identity and suppressive function under inflammatory conditions. A 2026 study in primary human Tregs identified an IRF4 regulatory element whose CRISPR excision protected cells in an in-vitro inflammatory model.

These are separate mechanisms. A therapy could engineer highly antigen-specific Tregs and still fail if the target effector cells resist suppression; alternatively, the Tregs could lose their own suppressive identity. Neither problem has yet been tested adequately in the Porret celiac engineered-Treg model.

A third issue is durability. A non-celiac mouse study showed antigen-specific Treg enrichment persisting at least three weeks after treatment cessation and through one acute virus-driven inflammatory challenge. This is encouraging proof-of-principle, but it is not evidence of long-term tolerance or celiac protection.

## 1. IL-15 can undermine suppression in celiac tissue

### Zanzi et al. 2011 — direct celiac tissue evidence

Zanzi and colleagues examined duodenal biopsies from untreated celiac patients, treated patients, and controls. They found increased CD4+CD25+FOXP3+ cells in active celiac mucosa. In autologous coculture, mucosal CD4+CD25+ cells were suppressive, but IL-15 impaired that activity. Cells from celiac patients appeared more sensitive to IL-15, possibly associated with increased IL-15 receptor expression.

Interpretation:
- The finding is not that celiac patients lack regulatory cells.
- Instead, regulatory cells can be present and suppressive under assay conditions, while the local cytokine environment weakens their effect.
- The study used polyclonal stimulation and naturally occurring mucosal Tregs, not Porret-style engineered gluten-specific Tregs.

Source: Zanzi et al. 2011, *The American Journal of Gastroenterology* 106:1308–1317. DOI: 10.1038/ajg.2011.80. PMID: 21468011. https://pubmed.ncbi.nlm.nih.gov/21468011/

### Ben Ahmed et al. 2009 — responder-cell mechanism

In human-cell experiments, IL-15 did not simply block de-novo Treg generation. In the presence of TGF-beta, it could promote acquisition of regulatory function by stimulated CD4 cells. In contrast, IL-15 made conventional CD4 and CD8 responder cells resistant to suppression by Tregs; PI3K activation was implicated, and the effect did not depend on rescuing responders from apoptosis.

This duality matters: IL-15 can support one aspect of regulatory-cell generation while undermining the ability of existing Tregs to control responder cells.

Source: Ben Ahmed et al. 2009, *The Journal of Immunology* 182:6763–6770. DOI: 10.4049/jimmunol.0801792. PMID: 19454671. https://pubmed.ncbi.nlm.nih.gov/19454671/

### Hmida et al. 2012 — clinical association

Hmida and colleagues reported that effector T cells from active celiac disease could be resistant to Treg suppression. Resistance was observed in intestinal intraepithelial lymphocytes in tested patients, and resistance of lamina propria/peripheral cells was associated with villous atrophy and higher serum IL-15. This supports the broader disease relevance of responder resistance, while remaining an observational/mechanistic study rather than proof that IL-15 is the sole cause.

Source: Hmida et al. 2012. PMID: 22108452. https://pubmed.ncbi.nlm.nih.gov/22108452/

## 2. Tregs themselves can become unstable

### Ho et al. 2026 — primary human Treg engineering

Ho and colleagues repeatedly stimulated primary human Tregs in vitro in the presence of IL-6, IL-1beta and IL-23. Under these conditions, cells progressively lost FOXP3 and HELIOS, downregulated suppressive markers, showed reduced suppression, and acquired inflammatory cytokine production.

The team identified increased accessibility at a distal regulatory element near IRF4. CRISPR-Cas9 excision of this element protected FOXP3/HELIOS identity and suppressive function in vitro under the tested inflammatory conditions.

Why it matters:
- Treg identity and function are engineering constraints, not assumptions.
- Genetic strategies to stabilize Treg identity may be worth studying in future antigen-specific cell platforms.
- The tested cytokine mixture did **not** include IL-15. This paper therefore does not show that IRF4 editing solves IL-15-mediated responder resistance.
- The work was not celiac-specific and did not test gluten-specific engineered Tregs in vivo.

Source: Ho et al. 2026, *Nature Immunology* 27:2143–2155. DOI: 10.1038/s41590-026-02655-8. PMID: 42768223. https://pubmed.ncbi.nlm.nih.gov/42768223/

## 3. What durability evidence actually exists?

### Pham et al. 2021 — antigen-specific Treg enrichment in mice

In an OVA-specific mouse model, repeated treatment combining a Treg-selective Fc-IL-2 mutein with antigen-targeted immunotherapy increased the proportion of antigen-specific Tregs by roughly three- to five-fold. The increase persisted for at least three weeks after treatment cessation. The enriched population also remained relatively represented during an acute OVA-expressing viral challenge.

Important limitations:
- This was an OVA model, not celiac disease.
- The readout was enrichment/frequency of antigen-specific Tregs, not long-term protection from celiac intestinal injury.
- Follow-up after treatment cessation was measured in weeks, not years.
- It does not establish stable tolerance in humans.

The study gives a useful experimental precedent for measuring persistence after withdrawal and under inflammatory challenge, but the bar for a celiac therapy is much higher.

Source: Pham et al. 2021, *ImmunoHorizons* 5:782–791. DOI: 10.4049/immunohorizons.2100051. PMID: 34583939. https://pmc.ncbi.nlm.nih.gov/articles/PMC11034776/

## 4. Integrating the findings with Porret et al. 2025

Porret et al. showed that human Tregs engineered with gluten-specific HLA-DQ2.5 TCRs could suppress effector responses to the same and a second gluten epitope in an HLA-DQ2.5 transgenic mouse model. That is a meaningful proof-of-principle for antigen-triggered bystander suppression.

However, the combined evidence suggests the following untested chain:

1. The engineered Treg reaches the relevant intestinal or draining-lymphoid compartment.
2. It encounters its cognate gluten peptide-HLA complex and activates.
3. It remains a stable FOXP3+ suppressive cell.
4. Nearby gluten-reactive effector cells remain susceptible to suppression despite IL-15 and other inflammatory signals.
5. Suppression persists after the therapeutic cells and/or tolerizing antigen are no longer being actively supplied.
6. The result is durable protection from intestinal disease activity, not merely a short-term change in a cellular assay.

Each step needs separate evidence. Success at step 2 does not prove steps 3–6.

## 5. Updated hypotheses

| ID | Hypothesis | Current evidence | Key missing test |
|---|---|---|---|
| H13 | Antigen-specific Treg/Tr1 therapy may be insufficient if IL-15 makes intestinal responder cells resistant to suppression. | Human celiac tissue and human-cell studies support the mechanism; not tested with engineered celiac Tregs. | Test engineered Treg suppression against IL-15-conditioned gluten-reactive responders. |
| H17 | Durable Treg therapy requires both stable regulatory-cell identity and responder-cell susceptibility to suppression. | Two distinct mechanisms are documented in separate human-cell studies. | Test both variables in the same celiac-relevant model. |
| H18 | Antigen-specific Treg populations can persist after treatment withdrawal and inflammatory challenge. | Demonstrated for at least three weeks in a non-celiac mouse model. | Establish longer persistence, stable lineage/function, and celiac-relevant protection. |
| H19 | Engineering Treg lineage stability may improve the reliability of antigen-specific Treg therapy. | 2026 primary human Treg in-vitro study supports IRF4-element editing under IL-6/IL-1beta/IL-23 exposure. | Determine whether such stabilization is compatible with gluten-specific TCR engineering and normal regulatory function. |

## 6. Highest-value conceptual experiments

These are research-design questions, not instructions for self-experimentation or clinical treatment.

1. **Responder resistance matrix:** compare suppression of gluten-specific responder cells with and without IL-15 conditioning; measure proliferation, cytokines, and cytotoxic readouts separately.
2. **Treg stability under challenge:** track FOXP3, HELIOS, TSDR methylation, suppressive phenotype, and inflammatory cytokine production after repeated stimulation.
3. **Combined failure-mode assay:** test stable engineered Tregs against IL-15-conditioned responders. This is the critical integration experiment.
4. **Antigen withdrawal:** remove continued antigen stimulation after initial regulatory-cell activation and measure persistence, lineage identity, and functional suppression over time.
5. **Tissue context:** repeat in relevant human intestinal tissue models or patient-derived systems, with appropriate controls for tissue access and viability.
6. **Breadth:** evaluate multiple gluten epitopes and HLA backgrounds rather than assuming a DQ2.5 two-epitope result generalizes.

## 7. Overall assessment

The strongest current conclusion is not that engineered Tregs will fail, nor that they will work. It is that **antigen specificity alone is insufficient evidence of therapeutic adequacy**.

A credible celiac Treg strategy would need to demonstrate:
- appropriate gluten/HLA recognition,
- bystander suppression across a sufficiently broad target repertoire,
- resistance to loss of regulatory identity,
- activity despite the IL-15-rich celiac tissue environment,
- persistence and function after treatment withdrawal,
- and protection against disease-relevant tissue injury.

The next research sprint should focus on the combined IL-15 responder-resistance and engineered-Treg suppression experiment. It is the most direct bridge between the promising Porret result and the known celiac intestinal immune environment.

## Evidence classification

- **Human celiac tissue/ex-vivo:** Zanzi et al. 2011; Hmida et al. 2012.
- **Human-cell mechanistic:** Ben Ahmed et al. 2009; Ho et al. 2026.
- **Non-celiac animal proof-of-principle:** Pham et al. 2021.
- **Celiac-relevant preclinical engineered-cell study:** Porret et al. 2025.
- **Clinical efficacy or durable human tolerance:** not established by these studies.

No treatment, dietary change, or gluten exposure is recommended. The project is for research and education only.


## 8. New refinement: IL-15 may favor responders without disabling Tregs

### Perna et al. 2013 — an important mechanistic distinction from cancer immunology

In human Treg/effector-cell assays from an EBV/cancer immunology setting, IL-15 did not reverse the intrinsic suppressive capacity of Tregs. Tregs expanded in IL-15 retained suppressive activity when later tested without cytokine. Instead, IL-15 preferentially promoted effector-cell proliferation, effector function, and resistance to apoptosis relative to Tregs. This let effector cells resist the *net effect* of regulation without requiring Tregs themselves to become defective.

This is not celiac evidence. It is a useful mechanistic analogy that prevents us from collapsing two different possibilities into one:
- **Intrinsic Treg failure:** the regulatory cell itself loses identity or suppressive machinery.
- **Responder competitive advantage:** the effector cell proliferates/survives strongly enough to overcome otherwise functional suppression.

In celiac disease, Zanzi et al. and Hmida et al. support IL-15-associated impairment of regulation/responder resistance in patient-derived systems. The Perna study suggests one possible cellular explanation, but does not establish that the same exact balance operates in the celiac intestine.

Source: Perna et al. 2013, *Clinical Cancer Research* 19:106–117. DOI: 10.1158/1078-0432.CCR-12-2143. PMID: 23149818. https://pubmed.ncbi.nlm.nih.gov/23149818/

## 9. New human tissue evidence: IL-15 blockade reduces injury-associated readouts ex vivo

Rotondi Aufiero et al. 2025 cultured jejunal biopsies from 10 untreated celiac patients for 24 hours with or without a neutralizing anti-IL-15 antibody. The antibody condition showed reduced epithelial perforin, Fas and HLA-E expression, fewer TUNEL-positive epithelial cells, and lower epithelial IFN-gamma expression in the tested samples. This adds a tissue-injury endpoint to the IL-15 story, beyond Treg/effector coculture assays.

Interpretation limits are substantial: this was a short ex-vivo organ-culture experiment, not treatment of patients; sample size was 10, with the epithelial IFN-gamma qPCR subset n=5; and the experiment does not establish long-term healing, clinical benefit, or a combination with engineered Tregs. It does, however, suggest IL-15 may be a multi-node amplifier of epithelial injury, affecting cytotoxic effector behavior as well as regulatory balance.

Source: Rotondi Aufiero et al. 2025, *Cells* 14:234. DOI: 10.3390/cells14030234. PMID: 39937025. https://pubmed.ncbi.nlm.nih.gov/39937025/

## 10. Revised central experiment and readouts

The central experiment should separate at least three axes rather than use a single suppression percentage:

1. **Regulatory-cell fitness:** engineered Treg viability, expansion, FOXP3/HELIOS, TSDR methylation, and suppressive function after repeated stimulation.
2. **Responder-cell competitive advantage:** gluten-specific effector proliferation, cell survival/apoptosis, cytokine production, and cytotoxic potential under IL-15 conditions.
3. **Tissue outcome:** epithelial injury readouts in an appropriate human tissue model, including IFN-gamma, perforin, Fas/HLA-E-associated pathways, and epithelial apoptosis.

A factorial design would compare conditions with and without IL-15, with and without antigen-specific eTregs, and with appropriate polyclonal-Treg/no-Treg controls. If IL-15 neutralization is included as a mechanistic comparator in a research model, it should be treated as a separate perturbation—not assumed to be a clinically viable combination. The key question is whether the engineered Tregs still add specific suppression when IL-15 is present, and whether that cellular effect translates into lower tissue injury readouts.

**Important design caveat:** the Porret 2025 study demonstrated antigen-dependent suppression of effector proliferation and gut migration in its HLA-DQ2.5 transgenic mouse model, but its abstract does not establish testing under IL-15-conditioned responder conditions, durable post-withdrawal control, or protection from histologic intestinal injury. We should not imply those tests were done.

## 11. Updated research judgment

The evidence supports IL-15 as a plausible multi-level barrier: it is associated with responder resistance, can support effector-cell survival/cytotoxic programs, and anti-IL-15 antibody reduced injury-associated readouts in celiac biopsy organ culture. Separately, inflammatory cytokines can destabilize human Tregs in vitro. These are converging but not yet integrated findings.

The highest-value gap is no longer just “does IL-15 affect suppression?” It is: **in a celiac-relevant human system, does antigen-specific engineered Treg activity remain effective when IL-15 simultaneously alters responder proliferation/survival and epithelial injury pathways?**


## 12. Systemic IL-15 trade-offs: NK cells and memory CD8 T cells

IL-15 is not a disease-specific cytokine. Constitutive IL-15 deficiency in mice causes major defects in NK-cell populations and reduces memory-phenotype CD8 T cells and selected IEL populations. Lodolce et al. also found impaired protection against vaccinia-virus challenge, even though knockout mice appeared healthy under specific-pathogen-free housing. Becker et al. found that primary antiviral CD8 responses and acute LCMV clearance could occur without IL-15, but virus-specific memory CD8 T cells gradually declined because proliferative renewal was impaired.

These knockout studies do not predict the magnitude of risk from transient pharmacologic inhibition or gut-restricted delivery. They do establish that sustained systemic IL-15 suppression could affect beneficial immune functions, and that absence of obvious illness under low-pathogen housing is not reassuring evidence of intact host defense.

A key translational design constraint is therefore to distinguish intestinal epithelial and lamina-propria IL-15 from systemic IL-15-dependent NK and memory CD8 biology. Abadie et al. 2020 provide a celiac-relevant mouse model in which IL-15 expression in both intestinal epithelium and lamina propria was required for villous atrophy after gluten feeding; this supports compartment-specific investigation, not a proven safe delivery method.

Sources:
- Lodolce et al. 2000, PMID 10704459, DOI 10.1084/jem.191.5.771: https://pubmed.ncbi.nlm.nih.gov/10704459/
- Becker et al. 2002, PMID 12070285, DOI 10.1084/jem.195.12.1541: https://pmc.ncbi.nlm.nih.gov/articles/PMC2193552/
- Abadie et al. 2020, DOI 10.1038/s41586-020-2003-8: https://pmc.ncbi.nlm.nih.gov/articles/PMC7047598/

This adds a fourth axis to the proposed experimental framework: systemic immune competence. Any IL-15 pathway research should distinguish local target engagement and epithelial protection from effects on NK-cell function and memory CD8 maintenance. This is a preclinical research consideration, not a treatment recommendation.
