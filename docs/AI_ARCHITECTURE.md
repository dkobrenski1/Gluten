# AI Research Assistant: Proposed Architecture

**Status:** Conceptual; implementation decisions are intentionally deferred until the research workflow is tested.

## Design principles

- Source-grounded outputs: claims link back to retrieved evidence.
- Reproducibility: record source versions, retrieval dates, prompts, model names/versions, and processing steps.
- Human review: AI extraction and synthesis are drafts requiring verification.
- Evidence-aware: distinguish clinical, human mechanistic, preclinical, computational, and speculative material.
- Privacy and licensing: respect source terms, copyright, and applicable data protections.

## Minimal architecture

1. **Source connectors:** PubMed / Europe PMC APIs and ClinicalTrials.gov API.
2. **Ingestion:** retrieve metadata and abstracts; obtain full text only where access and reuse are permitted.
3. **Normalization:** deduplicate records and normalize identifiers (DOI, PMID, NCT ID).
4. **Storage:** begin with structured files or SQLite/PostgreSQL; retain provenance and retrieval timestamps.
5. **Retrieval:** keyword and semantic search over permitted text.
6. **LLM analysis:** structured extraction, summaries, comparison, question generation, and critical review.
7. **Review interface:** browse papers, inspect source passages, correct extracted data, and export evidence tables.

## Suggested initial stack

- Python for data collection and analysis.
- SQLite for a local proof of concept; PostgreSQL if multi-user or hosted needs emerge.
- A lightweight interface (for example, Streamlit) only after the data workflow is clear.
- Existing general-purpose language models for reasoning and synthesis.
- Embeddings / retrieval-augmented generation (RAG) where they demonstrably improve search.
- GitHub for code, documentation, schemas, and versioned research notes.

These are candidates, not locked decisions. Evaluate model accuracy on a small, manually reviewed benchmark before expanding.

## Required record types

### Publication
DOI, PMID, title, authors, journal, date, abstract, study type, population/model, source URL, access status, retrieval date.

### Claim / finding
Claim text, evidence label, source publication, exact supporting passage or location, limitations, reviewer status.

### Clinical trial
NCT ID, title, sponsor, intervention, mechanism, phase, recruitment/status, endpoints, results links, last-verified date.

### Hypothesis
Statement, rationale, supporting claims, counterevidence, predictions, proposed tests, risks, confidence, review status.

## AI workflow safeguards

- Require citations for factual claims; reject unsupported statements.
- Verify citations resolve and actually support the associated claim.
- Never infer trial status from an old paper or press release when a current registry record is available.
- Ask the model to find disconfirming studies and alternative explanations.
- Preserve uncertainty and conflicting findings rather than forcing consensus.
- Keep model-generated hypotheses separate from curated evidence.
- Maintain a human-reviewed evaluation set to measure extraction and citation accuracy.

## Build sequence

1. Manual research templates and a small source register.
2. API-based metadata collection and deduplication.
3. Structured extraction on a small, reviewed sample.
4. Citation-grounded retrieval and synthesis.
5. Search/review interface and hypothesis tracking.

Do not fine-tune or train a model unless a validated use case and adequate high-quality data justify it.
