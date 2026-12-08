# Passerini et al. 2024 supporting dataset: file inventory and access status

**Dataset:** Passerini et al., “IL-10-producing regulatory cells impact on Celiac Disease evolution”  
**Repository record:** San Raffaele Open Research Data Repository, version 1  
**DOI:** 10.17632/nhzr85fts6.1  
**Dataset identifier:** nhzr85fts6  
**Published:** 2024-02-08  
**License:** CC BY 4.0  
**Linked article:** Passerini et al., Clinical Immunology 260 (2024), 109923; DOI 10.1016/j.clim.2024.109923  
**Review date:** 2026-12-07

## What is verified

The repository landing page describes this deposit as containing the clinical and immunological data used in the paper. It explicitly identifies an additional `Raw data description.rtf` file as the guide for associating raw values with manuscript figures and tables.

The indexed file inventory contains 18 figure-linked CSV files and one RTF guide:

| File | Size |
|---|---:|
| Figure 1A.csv | 1.97 KB |
| Figure 1B.csv | 1.57 KB |
| Figure 1C.csv | 2.46 KB |
| Figure 1D.csv | 1.28 KB |
| Figure 2A.csv | 72 B |
| Figure 2B.csv | 632 B |
| Figure 2C.csv | 393 B |
| Figure 3A.csv | 1.15 KB |
| Figure 3C.csv | 2.26 KB |
| Figure 3E.csv | 1.06 KB |
| Figure 4B.csv | 405 B |
| Figure 4C.csv | 574 B |
| Figure 5A_5B.csv | 393 B |
| Figure 6A.csv | 799 B |
| Figure 6B.csv | 1.59 KB |
| Figure 6C.csv | 842 B |
| Figure 6D.csv | 228 B |
| Figure 7A.csv | 845 B |
| Figure 7B.csv | 346 B |
| Raw data description.rtf | File size not shown in indexed record |

This is a useful and unusually figure-linked deposit. It is more than a generic supplementary table: it may permit checking which participant-level or group-level values underlie the paper's plots, provided the RTF explains identifiers, units, assay definitions and grouping.

## Access and analysis status

The repository landing page and indexed search record were accessible. The repository's API documentation describes public-dataset endpoints and an open OAI-PMH harvesting route, but the web retrieval interface did not expose the dynamic file-download controls or the raw file bytes during this review. Direct API endpoint retrieval was also unavailable through the current research environment.

**No CSV or RTF file has yet been downloaded, parsed or analyzed in this project.** Do not describe this as a completed reanalysis. The file names, sizes and existence are verified from the repository's indexed record only.

## Priority extraction plan

Once file bytes are accessible:

1. Retrieve and parse `Raw data description.rtf` first.
2. Map each CSV to the manuscript figure/table, endpoint, assay, units, cohort and comparison.
3. Determine whether rows represent individual participants, technical replicates, cell counts, or group summaries.
4. Identify sample identifiers and group labels; check whether data are paired or longitudinal.
5. Reconcile all n values with the paper and distinguish missing observations from biological zeros.
6. Reproduce the published plots descriptively before exploring any new comparisons.
7. Keep potential celiac, active celiac, treated celiac and controls separate; do not pool mucosal and circulating measurements.
8. Preserve small sample sizes and avoid treating cells, wells or technical replicates as independent participants.
9. Do not infer causality from group differences or ex-vivo blockade results.

## Questions this dataset could help answer

- Are the published differences in mucosal DC-10 frequency between potential and active celiac driven by a few participants or broadly distributed?
- Do gliadin-specific IL-10-producing and IFN-gamma-producing T-cell measurements coexist within the same participants?
- How do sample sizes and missingness differ across figures and assay types?
- Are the treated-disease Tr1 findings absolute frequencies, relative fractions, or both?
- Can the combined IL-10/TGF-beta blockade experiment be re-expressed at the donor level without pseudoreplication?

The deposit may support descriptive reanalysis of published endpoints. It is unlikely, by itself, to prove that DC-10 or IL-10-producing cells causally protect the mucosa in vivo.

## Sources

- Dataset landing page: https://ordr.hsr.it/datasets/nhzr85fts6/1
- NLM Dataset Catalog record: https://datasetcatalog.nlm.nih.gov/dataset?q=0001355294
- Repository API documentation: https://ordr.hsr.it/api/docs/
- Article full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10905269/
- Article DOI: https://doi.org/10.1016/j.clim.2024.109923

---
**Evidence classification:** Dataset availability and file inventory verified from repository metadata. Raw values not yet accessed. No reanalysis performed.


## API route investigation (2026-12-08)

The repository's current API documentation identifies the platform as Digital Commons Data and records an API migration effective 1 October 2024: requests should use `https://api.data.mendeley.com`, not the legacy `api.mendeley.com`. The current API uses OpenID Connect/OAuth 2.0 authentication. Documented public-dataset routes include:

- `GET /datasets/{id}?version=1` — dataset metadata;
- `GET /datasets/{id}/files?version=1` — file inventory;
- `GET /datasets/{id}/files/{file_id}?version=1` — file metadata;
- `GET /datasets/{id}/files/{file_uuid}/file_downloaded?version=1` — redirect to a file download;
- `GET /datasets/{id}/zip?version=1` and `/zip/file_downloaded?version=1` — ZIP metadata and download redirect.

The same documentation identifies an open OAI-PMH endpoint at `https://data.mendeley.com/oai` that does not require authorization, intended for harvesting public repository records. OAI-PMH is a metadata-harvesting route; do not assume it exposes raw file bytes. The current API's dataset/file endpoints are documented with OAuth2 authorization, so metadata harvesting and raw-file retrieval may require different access paths.

The API documentation is now verified, but live endpoint execution did not succeed through the available retrieval interface. No file UUIDs, download URLs, or raw file contents have been obtained. The next concrete attempt should be an OAI-PMH Identify/ListRecords request for the repository record, followed by checking whether the harvested metadata exposes stable file links. If not, an authorized API client or direct institutional repository support may be needed. Do not request or use an OAuth token from the user unless a secure, supported authentication workflow is available.

Sources: https://ordr.hsr.it/api/docs/ ; https://data.mendeley.com/oai ; https://dev.mendeley.com/methods.
