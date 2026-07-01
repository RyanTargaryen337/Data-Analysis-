# Scientific EDA Report: [File Name]

**Analyst:** [Name]
**Date:** [YYYY-MM-DD]
**File:** [file path]
**File size:** [size on disk]

---

## 1. Format Identification

| Property | Value |
|---|---|
| Extension | [.ext] |
| Category | [chemistry / bioinformatics / microscopy / spectroscopy / proteomics / general] |
| Format name | [e.g. FASTQ — sequence with quality scores] |
| Recommended library | [e.g. Biopython — Bio.SeqIO] |
| Reference entry | `references/scientific_format_categories.md` — [category] |

---

## 2. Structure / Dimensions

*(For tabular/general formats: copy shape, dtypes, memory from `format_router.py`. For domain-specific formats: dimensions relevant to that format — e.g. sequence count, image XYZCT, spectral range.)*

| Property | Value |
|---|---|
| Row/record/frame count | |
| Column/channel/dimension count | |
| Data type(s) | |

---

## 3. Data Quality / Completeness

| Check | Result | Notes |
|---|---|---|
| Missing / invalid values | | |
| Metadata consistency (stated vs. actual dimensions) | | |
| File truncation / corruption signs | | |
| Duplicate records | | |

---

## 4. Statistical / Domain Summary

*(Tabular: mean/median/std per numeric column, from pandas profile. Domain-specific: e.g. GC content + quality-score distribution for FASTQ, intensity histogram per channel for imaging, peak list for spectra.)*

| Metric | Value |
|---|---|
| | |

---

## 5. Key Findings

- [Notable pattern 1]
- [Potential data quality issue]
- [Anything inconsistent with expected format spec]

---

## 6. Recommendations

| Area | Recommendation |
|---|---|
| Preprocessing | [e.g. quality filtering, normalization, format conversion] |
| Appropriate analyses | [e.g. differential expression, structure alignment, peak fitting] |
| Visualization | [e.g. quality-score histogram, Ramachandran plot, channel overlay] |
| Required libraries | [libraries needed for full parsing/analysis beyond this skill's scope] |

---

## 7. Sign-off

- [ ] Format correctly identified
- [ ] Quality checks reviewed
- [ ] Recommendations actionable for next analysis step

**Status:** [Ready for downstream analysis / Needs reformatting / Escalate — unknown format]
