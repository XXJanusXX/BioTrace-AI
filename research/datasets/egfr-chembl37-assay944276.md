# EGFR ChEMBL source snapshot protocol

**Status:** acquisition protocol; not yet executed or frozen.  
**Candidate source:** ChEMBL 37 REST API.  
**Target:** CHEMBL203 — human epidermal growth factor receptor (EGFR).  
**Candidate assay:** CHEMBL944276 — inhibition of human recombinant EGFR.  
**Activity endpoint:** IC50, assay-specific.  
**Expected source count:** 181 IC50 records, as displayed by the ChEMBL assay record when this protocol was prepared.

## Rationale and separation from prior work

The assay is a single-protein, human recombinant EGFR binding assay. It avoids pooling IC50 measurements across different assay formats, laboratories, cell systems, or mutation contexts. A separate published educational benchmark has already used other ChEMBL 37 EGFR assays (CHEMBL5736995 and CHEMBL3705421); BioTrace-AI should not reuse its labels, splits, metrics, or conclusions as original results. The selected assay CHEMBL944276 is a different assay record and requires its own source verification.

## Acquisition

Run from the repository root:

```bash
python scripts/acquire_egfr_chembl.py
```

The downloader:
- queries only CHEMBL944276 and standard_type IC50;
- checks the assay and target identity, organism, assay type, confidence score and expected row count;
- preserves the activity records, standardized values, units, relation, pChEMBL, validity flags, duplicate flags, molecule IDs, SMILES, assay IDs and publication IDs;
- writes raw JSON, a flat CSV, source metadata, and an acquisition QA summary;
- computes SHA-256 hashes for the saved files;
- fails closed if the source contract differs from the frozen expectations.

Output defaults to `data/external/chembl37_egfr_chembl944276/`. These files are external research inputs and must not be committed until the data licence, attribution and repository redistribution policy are reviewed.

## Curation gates — not yet passed

1. Confirm the API's current dataset/release and the assay metadata against the ChEMBL 37 release.
2. Review all 181 source rows; preserve records with missing structures, non-exact relations, non-nM values, data-validity comments, and potential-duplicate flags in the raw source.
3. Check molecular identity and parent-structure consistency; canonicalize structures with a pinned RDKit version. Do not treat exact SMILES string equality as chemical identity.
4. Inspect the distribution of exact IC50 values and assay qualifiers. Do not convert censored values (for example, `>` or `<`) into exact values.
5. Decide whether a binary classification task is defensible. Any activity thresholds and excluded grey zone must be specified before model fitting and justified in the protocol; do not infer them from model performance.
6. If the retained sample or class counts are too small, stop the binary demonstrator and use a continuous endpoint or a different predeclared assay. Do not weaken the filters simply to obtain a model run.
7. Preserve all exclusion decisions and reasons in a machine-readable curation ledger.

## Label and evaluation policy

No active/inactive labels are assigned by the acquisition script. A pChEMBL transformation is permitted only for exact, positive, standardized IC50 values in nM and must be checked against ChEMBL's pChEMBL field. ChEMBL defines pChEMBL as `-log10(molar concentration)` for supported activity types and applies validity and relation requirements; it is not interchangeable with arbitrary assay readouts.

A single assay remains a single experimental context. A second assay may be considered a transport/replication evaluation only after its assay context and chemical overlap are independently reviewed. Do not pool assay labels to increase sample size.

## Attribution and licence

ChEMBL data are made available under CC BY-SA 3.0. Cite the ChEMBL database paper: Zdrazil et al. (2023), *Nucleic Acids Research*, DOI: 10.1093/nar/gkad1004, and identify the ChEMBL release and retrieval date in every derived dataset artifact. Review share-alike obligations before redistributing adapted data.

## Current status

The source is selected for acquisition, but the snapshot has not been downloaded or independently validated in this workspace. No curated dataset, activity labels, biological result, or model performance claim is available yet.
