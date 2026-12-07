# Literature Search and Curation Protocol

**Protocol version:** 0.1  
**Created:** 2026-12-07  
**Status:** Pilot protocol; refine after the first screening batch.

## 1. Research objective

Identify and curate literature that explains celiac disease mechanisms and evaluates interventions that could prevent gluten-triggered disease activity or restore durable gluten tolerance.

## 2. Databases and registries

Primary sources:
- PubMed / MEDLINE
- Europe PMC
- ClinicalTrials.gov (for trial records, not publications)
- Publisher full text and institutional repositories when openly and legally available

Supplementary sources:
- Reference lists of high-quality reviews and landmark papers
- WHO ICTRP or other trial registries when needed
- Preprints for early signals only, clearly labeled as not peer reviewed

## 3. Initial topic buckets

1. Disease pathogenesis and immunobiology
2. Gluten peptides, TG2, and antigen processing
3. HLA-DQ2/DQ8 and gluten-specific CD4+ T cells
4. T-cell memory, clonotypes, and immune persistence
5. Regulatory T cells and antigen-specific tolerance
6. Innate immunity, IL-15, epithelial stress, and intraepithelial lymphocytes
7. Barrier function, mucosal injury, and healing
8. Microbiome and environmental modifiers
9. Therapeutic interventions and clinical trials
10. Biomarkers and endpoints for disease activity / tolerance

## 4. Example PubMed search strings

Run each query separately and save the exact query, date, database, and result count.

**Core immunopathogenesis**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (immunopathogenesis[tiab] OR pathogenesis[tiab] OR immunology[tiab])`

**Gluten-specific T cells**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (gluten-specific T cell*[tiab] OR CD4 T cell*[tiab] OR HLA-DQ[tiab] OR tetramer*[tiab])`

**Immune tolerance**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (tolerance[tiab] OR tolerization[tiab] OR regulatory T cell*[tiab] OR antigen-specific[tiab])`

**Therapeutic trials**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (treatment[tiab] OR therapy[tiab] OR therapeutic[tiab] OR trial[tiab])`

**TG2**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (transglutaminase 2[tiab] OR TG2[tiab] OR TGt[tiab])`

**Epithelial / innate response**
`("Celiac Disease"[Mesh] OR celiac[tiab] OR coeliac[tiab]) AND (IL-15[tiab] OR epithelial stress[tiab] OR intraepithelial lymphocyte*[tiab] OR barrier[tiab])`

These are starting queries, not a validated systematic-review search. Expand synonyms and use controlled vocabulary as screening reveals terminology gaps.

## 5. Inclusion criteria

Include:
- Peer-reviewed human clinical or mechanistic studies relevant to celiac disease.
- Relevant preclinical studies where they illuminate a plausible mechanism or therapeutic strategy.
- High-quality reviews and guidelines for orientation and evidence mapping.
- Negative, null, and inconclusive studies, not only positive findings.
- Clinical trial publications and registry records with identifiable trial IDs.

## 6. Exclusion / separate handling

Exclude from the core evidence set:
- Studies of non-celiac gluten sensitivity unless they directly inform a clearly stated comparison.
- General wheat allergy studies without a defensible celiac-disease connection.
- Opinion pieces with no new data (may be retained in a commentary collection).
- Duplicate reports (link companion publications rather than count as independent studies).
- Promotional claims not supported by a peer-reviewed publication or registry record.

Keep preprints, conference abstracts, patents, and sponsor announcements in separate evidence categories; do not mix them with peer-reviewed clinical evidence.

## 7. Screening workflow

For each candidate:
1. Deduplicate by PMID, DOI, trial ID, then normalized title.
2. Screen title and abstract for relevance.
3. Assign one or more topic tags.
4. Classify evidence type and study design.
5. Record population / model, intervention or exposure, comparator, endpoints, and major findings.
6. Record limitations and possible conflicts of interest.
7. Link key claims to the exact source passage, figure, table, or abstract section.
8. Set curation status honestly: seed, screened, or full_text_reviewed.

## 8. Evidence labels

- Human clinical: interventional or observational human study
- Human mechanistic: human tissue, patient-derived cells, or ex-vivo work
- Preclinical: animal or laboratory model
- Review / guideline: secondary synthesis or clinical guidance
- Computational: in-silico analysis or prediction
- Registry: trial record, not a peer-reviewed study

Study design and risk of bias must still be assessed within each category.

## 9. Quality and bias fields

Capture where applicable:
- Sample size and population
- Randomization, blinding, comparator, and follow-up
- Pre-specified primary endpoint
- Attrition and missing data
- Multiplicity / exploratory analyses
- Funding and author conflicts
- Reproducibility and consistency with other studies
- Whether the endpoint demonstrates symptom change, immune response, histology, or durable gluten tolerance

## 10. Search log

For each search run, record:
- Search ID
- Database
- Exact query
- Search date
- Filters / date range
- Number retrieved
- Number screened
- Number included
- Notes on changes to the query

Do not describe this as a systematic review unless the protocol, screening, and reporting meet an appropriate systematic-review standard.
