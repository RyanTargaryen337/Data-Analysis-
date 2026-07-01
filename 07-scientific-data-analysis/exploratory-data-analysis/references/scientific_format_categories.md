# Scientific File Format Categories

Condensed extension → category lookup with library guidance and suggested EDA approach.
Adapted from the K-Dense AI `claude-scientific-skills` exploratory-data-analysis skill's
six-category taxonomy; trimmed to representative extensions rather than the full 200+.

## 1. Chemistry and molecular formats

| Extension | Format | Typical data |
|---|---|---|
| `.pdb`, `.cif` | Protein Data Bank / Crystallographic Information File | 3D atomic coordinates, residues, secondary structure |
| `.mol`, `.mol2`, `.sdf` | Small-molecule structure | Atoms, bonds, 2D/3D coordinates |
| `.xyz` | Generic coordinate format | Atom symbols + Cartesian coordinates |
| `.gro`, `.dcd`, `.xtc`, `.trr` | Molecular dynamics trajectory | Time-resolved atomic positions |
| `.log`, `.fchk`, `.cube` | Computational chemistry output | Energies, orbitals, volumetric data |

**Python libraries:** `Biopython` (`Bio.PDB`), `RDKit`, `MDAnalysis`
**EDA approach:** structure validation (bond lengths/angles), B-factor distribution, missing-residue detection, Ramachandran plots, trajectory RMSD over time.

## 2. Bioinformatics and genomics formats

| Extension | Format | Typical data |
|---|---|---|
| `.fasta` | Sequence | Nucleotide/protein sequences |
| `.fastq` | Sequence + quality | Reads with per-base quality scores |
| `.sam`, `.bam` | Alignment | Reads mapped to a reference |
| `.vcf` | Variant call | SNPs, indels, genotypes |
| `.bed`, `.gff`, `.gtf` | Annotation | Genomic feature coordinates |
| `.h5ad`, `.loom`, `.mtx` | Single-cell expression matrix | Cells × genes counts |

**Python libraries:** `Biopython`, `pysam`, `scanpy`/`anndata`, `pyBigWig`
**EDA approach:** read count and length distribution, GC content, quality-score profile (FASTQ), mapping rate (BAM), variant density and Ti/Tv ratio (VCF), per-cell/per-gene count distributions (single-cell).

## 3. Microscopy and imaging formats

| Extension | Format | Typical data |
|---|---|---|
| `.tif`, `.ome.tiff` | Generic/OME microscopy image | Multi-dimensional pixel arrays (X,Y,Z,C,T) |
| `.nd2`, `.lif`, `.czi`, `.ims` | Vendor microscopy formats (Nikon/Leica/Zeiss/Imaris) | Same, with vendor metadata |
| `.dcm` | DICOM | Medical imaging + patient/study metadata |
| `.nii` | NIfTI | Neuroimaging volumes |
| `.svs` | Whole slide image | Multi-resolution pyramidal image |

**Python libraries:** `tifffile`, `aicsimageio`, `nd2reader`, `pydicom`, `nibabel`, `openslide-python`
**EDA approach:** check dimensions (X,Y,Z,C,T) and bit depth, extract channel/timepoint metadata, spatial calibration, intensity histograms per channel.

## 4. Spectroscopy and analytical chemistry formats

| Extension | Format | Typical data |
|---|---|---|
| `.fid` | Raw NMR free induction decay | Time-domain NMR signal |
| `.mzML`, `.mzXML`, `.raw` | Mass spectrometry | m/z vs. intensity spectra |
| `.jdx` | JCAMP-DX | IR/Raman/UV-Vis spectra |
| `.spc` | Galactic SPC | Generic spectroscopic data |
| `.wdf` | Raman (Renishaw) | Raman spectra + map metadata |

**Python libraries:** `nmrglue`, `pymzml`, `pyteomics`
**EDA approach:** baseline/noise assessment, peak picking, spectral range and resolution check, replicate/scan overlay comparison.

## 5. Proteomics and metabolomics formats

| Extension | Format | Typical data |
|---|---|---|
| `.mzML`, `.mgf` | MS spectra | Peptide/metabolite spectra |
| `.pepXML`, `.protXML` | Search engine output | Peptide/protein identifications |
| `.mzid`, `.mzTab` | Standardized identification/quantification | Cross-tool identification results |
| `.sky` | Skyline document | Targeted proteomics results |

**Python libraries:** `pyteomics`, `pymzml`
**EDA approach:** identification rate and FDR distribution, peptide/protein count, missing-value pattern across runs, retention-time consistency.

## 6. General scientific data formats

| Extension | Format | Typical data |
|---|---|---|
| `.csv`, `.tsv`, `.xlsx` | Tabular | Rows/columns of measurements |
| `.json` | Structured records | Nested key-value data |
| `.npy`, `.npz` | NumPy array | N-dimensional numeric arrays |
| `.hdf5`, `.h5` | Hierarchical | Nested datasets + attributes |
| `.parquet` | Columnar tabular | Large tabular datasets |
| `.mat` | MATLAB | Mixed variables |
| `.nc` | NetCDF | Multi-dimensional gridded scientific data (climate, oceanography) |

**Python libraries:** `pandas`, `numpy`, `h5py`, `scipy.io`, `xarray`
**EDA approach:** shape/dtype check, missing-value profile, summary statistics, duplicate detection, correlation structure — this is the only category `scripts/format_router.py` profiles directly (pandas/numpy only, no extra dependencies).

## Unknown extensions

If an extension isn't in this table:
1. Ask the user what produced the file (instrument, software, pipeline step).
2. Check whether it's a vendor-specific variant of a listed format.
3. Inspect whether the file is text or binary (`file <path>` or read first bytes) and report that much.
4. Do not guess a specialized library at random — recommend the user confirm the producing tool.
