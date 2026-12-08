# Naive adaptive immune receptor repertoires: HLA-DQ2.5 confounding in celiac classification

**Study:** Officer et al. 2026, *Naïve adaptive immune receptor repertoires in celiac disease assessed by machine learning; impact of the HLA-DQ2.5 allotype on the TCR repertoire*. Immunogenetics 78, article 20. DOI: 10.1007/s00251-026-01412-3. PMID 42649420. PMCID PMC13518406.

- Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC13518406/
- DOI: https://doi.org/10.1007/s00251-026-01412-3
- PubMed: https://pubmed.ncbi.nlm.nih.gov/42649420/

## Main result

The authors applied machine learning to naïve CD4 TCR and naïve BCR repertoires from independent cohorts. Naïve CD4 TCR variable-gene frequencies gave moderate celiac-versus-control classification (median AUROC about 0.72), but this signal was largely explained by the greater frequency of HLA-DQ2.5 carriers in the celiac group. TCR variable-gene frequencies predicted HLA-DQ2.5 status itself with high accuracy (median AUROC about 0.93). When diagnosis classification was restricted to HLA-DQ2.5-positive individuals, the TCR repertoire models no longer accurately distinguished celiac disease from controls. Naïve BCR repertoires did not classify celiac disease in the tested datasets.

The main TCR cohort included 103 celiac cases and 103 controls. The independent BCR dataset included 102 cases and 102 controls; a second BCR dataset included 48 cases and 44 controls. The TCR and first BCR datasets are held under controlled access at EGA (EGAS50000001882 and EGAS50000001881); the second BCR dataset is available through ENA PRJEB26509.

## Relevance to the gluten-tolerance project

This is not a Tr1 or tolerance study. Its value is methodological and mechanistic context:

1. **HLA is a major repertoire-shaping variable.** TCR gene-use patterns can reflect germline HLA background, not necessarily celiac-specific antigen experience or pathogenic function.
2. **Do not confuse susceptibility with active disease state.** Naïve repertoire differences may encode HLA-linked predisposition; they do not establish gluten-specific memory, effector activity or regulatory capacity.
3. **Control HLA before interpreting TCR patterns.** In the Jones et al. 2026 antigen-resolved dataset, all four celiac donors are HLA-DQ2.5-positive. This removes between-HLA-allotype variation from that small comparison, but donor-level differences and sampling imbalance remain important.
4. **Keep receptor and cell-state axes separate.** TCR sequence/epitope specificity describes antigen recognition; transcriptional and functional assays describe the cell's state. Neither axis alone establishes tolerance.

## Implications for planned analysis

- Retain HLA genotype/allotype as explicit metadata wherever available.
- Avoid pooling HLA-DQ2.5 and DQ8 cohorts without stratification or a justified model.
- When evaluating TCR clonotype or V/J-gene associations, test whether they persist within HLA strata.
- In the Jones dataset, compare cell states within donors and epitope strata; do not interpret TCR gene-use patterns as evidence of regulatory differentiation.
- For future cross-cohort work, distinguish antigen-specific clonotypes from broad repertoire composition.

## Limitations

The study addresses naïve peripheral repertoires, not the antigen-experienced gluten-specific CD4 cells that drive intestinal pathology. The main conclusion is a warning about HLA confounding, not evidence that naïve TCR composition causes celiac disease or determines tolerance. Controlled-access EGA data are not directly available for this project without an approved access request.

## Evidence classification

- **Human observational / repertoire analysis:** direct.
- **Machine-learning classification:** direct, but HLA confounding explains the headline signal.
- **Celiac tolerance mechanism:** indirect relevance only.
- **Therapeutic implication:** none established.
