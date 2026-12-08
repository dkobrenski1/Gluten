# Reproducible celiac single-cell analysis

This folder contains reproducible analysis utilities. No raw or processed data are committed here; use the source repositories and preserve their original metadata and checksums.

## Priority experiment

Compare the human Tr1 reference from Cepika et al. 2026 (GSE261033) with the antigen-resolved gluten-specific CD4 cells from Jones et al. 2026 (Zenodo DOI 10.5281/zenodo.20721145).

The Jones dataset is especially useful because every analyzed CD4 cell was assigned gluten peptide-HLA dextramer specificity, paired TCRαβ and donor identity. The Tr1 reference provides an independent multiomic molecular signature. This comparison can identify candidate Tr1-like programs among confirmed gluten-reactive cells, but cannot prove suppressive function or lineage conversion.

## Step 1: inspect the Zenodo deposit

From the repository root:

```bash
python -m pip install -r analysis/requirements.txt
python analysis/inspect_zenodo_record.py --metadata data/metadata/jones_zenodo_record.json
```

This is metadata-only by default. Review the file inventory and sizes before downloading anything.

To download a selected file, copy its exact key from the inventory:

```bash
python analysis/inspect_zenodo_record.py --download --file "EXACT_FILE_KEY"
```

To download all files, omit `--file`. Some files may be large. Downloads are stored under `data/raw/jones_2026/` by default.

## Step 2: inspect before parsing

Do not assume a particular matrix format. After retrieving the manifest:
- identify whether counts are raw or normalized;
- locate cell metadata, donor labels, epitope/dextramer labels, TCR clonotypes and cluster labels;
- identify the authors' original code and reproduce their filtering/annotation first;
- record package versions and exact file checksums;
- retain all four donor identities and avoid treating cells as independent replicates.

## Step 3: planned Tr1 signature comparison

The planned comparison should:
1. use the published Cepika Tr1 signature rather than a hand-picked marker panel;
2. compare candidate Tr1 scores with matched activated Th1-like, classical FOXP3+ Treg and cytotoxic CD4 populations;
3. report regulatory, activation/checkpoint, interferon and cytotoxic modules separately;
4. perform sensitivity analysis after excluding generic activation and interferon-response genes;
5. summarize results at donor level and show each donor separately;
6. avoid calling any cell Tr1 without functional evidence.

## Guardrails

- Never infer gluten specificity from a transcriptional signature; use the dextramer annotations.
- Never infer suppressive function from FOXP3, IL10 or checkpoint expression alone.
- Do not infer Tfh-to-Tr1 lineage conversion from cross-sectional transcriptomes.
- Do not pool unrelated studies as if they were matched donors.
- No patient gluten exposure or self-experimentation is part of this research workflow.
