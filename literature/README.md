# Curated Literature Collection

This directory contains the project's working bibliography and curation rules.

## Files

- `seed_literature.csv` — initial manually selected starter set. It is a starting bibliography, not a systematic review and not an exhaustive database.
- `SEARCH_PROTOCOL.md` — search strategy, inclusion rules, screening workflow, and update procedure.

## Record status

Each record has a curation status:
- `seed`: deliberately selected as a high-value starting reference; abstract-level screening may still be incomplete.
- `screened`: title/abstract and metadata checked against the project criteria.
- `full_text_reviewed`: full text reviewed and structured extraction completed.
- `excluded`: excluded with a recorded reason.

Do not mark a paper `full_text_reviewed` unless the full text was actually examined.

## Evidence handling

A review article is useful for orientation but is not primary evidence for an individual experimental claim. Link key claims to the underlying primary study whenever possible. Keep the study design and model/population explicit. Do not interpret a positive biomarker or short gluten-challenge result as proof of durable clinical tolerance.

## Updating

Before adding a record:
1. Search by DOI, PMID, and title to prevent duplicates.
2. Verify metadata against PubMed or the publisher.
3. Capture the abstract and full text only where legally accessible.
4. Add topic tags and a brief neutral relevance note.
5. Record screening status and the date checked.
6. Add a structured extraction only after reading the relevant paper.
