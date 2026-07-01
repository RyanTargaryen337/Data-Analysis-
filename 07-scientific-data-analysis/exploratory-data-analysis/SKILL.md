---
name: exploratory-data-analysis
description: Detect the format of a scientific data file (chemistry, genomics, imaging, spectroscopy, proteomics, or general) and profile it with format-appropriate checks before deeper analysis.
---

## When to use
- You're handed a scientific data file and don't yet know what format it is or how to open it
- User asks to "explore", "profile", or "characterize" a scientific dataset before analysis
- You need to recommend which Python library and EDA approach fits an unfamiliar file extension
- A pipeline ingests mixed scientific file types and you need a consistent triage step before format-specific tooling takes over

## Process
1. **Identify the extension** — take the file's extension (including compound ones like `.ome.tiff` or `.mzML`) and look it up in `references/scientific_format_categories.md`.
2. **Resolve the category** — match the extension to one of six categories: chemistry/molecular, bioinformatics/genomics, microscopy/imaging, spectroscopy, proteomics/metabolomics, or general scientific (tabular/array). If the extension isn't listed, fall back to inspecting whether the file is text or binary and note it as unclassified.
3. **Run detection and routing** — run `scripts/format_router.py --input <file>` to get the category, format description, and recommended Python libraries for reading it.
4. **Profile what's runnable now** — for general/tabular formats (CSV, TSV, Parquet, Excel, JSON, NPY) the script also loads the file with pandas/numpy and prints shape, dtypes, null rates, and summary statistics directly. For domain-specific binary formats (PDB, FASTQ, ND2, mzML, etc.) the script reports the category and library guidance only — actual parsing requires the specialized library named in the reference (e.g. Biopython, RDKit, tifffile), which is outside this skill's dependency footprint.
5. **Apply the suggested EDA approach** — for domain-specific formats, follow the "EDA Approach" bullets in the reference entry (e.g. GC content and quality-score distributions for FASTQ, B-factor and Ramachandran checks for PDB) using the recommended library.
6. **Assess data quality and completeness** — regardless of format, check file size vs. expected content, missing/invalid values, and metadata consistency (e.g. stated dimensions vs. actual array shape).
7. **Write the report** — fill `assets/scientific_eda_report_template.md` with the format identification, profiling output (or library-guided findings), quality notes, and recommended next-step analyses or visualizations.

For very large files, sample a representative subset (first N records, or memory-mapped access for HDF5/NPY) rather than loading everything.

## Inputs the skill needs
- Required: path to the data file, including its extension
- Optional: known domain context (e.g. "this is an NMR spectrum") if the extension alone is ambiguous
- Optional: sample size cap for large files (defaults to full file for tabular data under typical size, first 10k records otherwise)

## Output
- `assets/scientific_eda_report_template.md` (filled) — format identification, profiling/quality findings, and downstream recommendations
- Console output from `scripts/format_router.py` — category, format description, library guidance, and (for tabular formats) a live profile
- A short list of recommended next analyses and required libraries for formats this skill doesn't parse directly
