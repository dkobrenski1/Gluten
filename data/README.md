# Data Directory

Use this directory for small, reproducible project data assets and schemas.

## Suggested organization

- `schemas/` — JSON schemas and controlled vocabularies.
- `examples/` — small synthetic or openly reusable example records.
- `processed/` — derived datasets that can be regenerated from documented sources.

Large source corpora, publisher PDFs, copyrighted full text, patient-level data, credentials, and private information should not be committed here.

## Provenance requirements

For every imported or derived dataset, record:
- Original source and access URL/API
- Retrieval date
- Search query or API parameters
- License / terms and permitted use
- Transformation steps and script version
- Known limitations

Do not commit personal health information or identifiable patient data. Prefer public, de-identified, appropriately licensed research data.
