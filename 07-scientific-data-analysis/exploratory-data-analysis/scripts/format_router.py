"""
Detect a scientific data file's format category and print library/EDA guidance.
For general/tabular formats (CSV, TSV, Excel, JSON, Parquet, NPY) also runs a
live pandas/numpy profile, since those are the only formats this skill parses
directly (no chemistry/bioinformatics/imaging dependencies).

Usage:
    python format_router.py --input data.fastq
    python format_router.py --input readings.csv
"""

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

# extension -> (category, format_name, libraries, eda_approach)
FORMAT_LOOKUP = {
    ".pdb": ("chemistry", "Protein Data Bank", "Biopython (Bio.PDB), MDAnalysis",
             "structure validation, B-factor distribution, missing-residue detection"),
    ".cif": ("chemistry", "Crystallographic Information File", "Biopython (Bio.PDB)",
             "structure validation, unit cell / symmetry check"),
    ".mol": ("chemistry", "MDL Molfile", "RDKit",
             "bond/atom count, valence check, 2D depiction"),
    ".sdf": ("chemistry", "Structure-Data File", "RDKit",
             "per-molecule property distribution, substructure counts"),
    ".xyz": ("chemistry", "XYZ coordinates", "RDKit, ASE",
             "atom count, bounding box, bond-length sanity check"),
    ".gro": ("chemistry", "GROMACS trajectory", "MDAnalysis",
             "trajectory RMSD over time, box size stability"),
    ".fasta": ("bioinformatics", "Sequence (FASTA)", "Biopython (Bio.SeqIO)",
               "sequence count, length distribution, GC content"),
    ".fastq": ("bioinformatics", "Sequence + quality (FASTQ)", "Biopython (Bio.SeqIO)",
               "read count, length distribution, quality-score profile, GC content"),
    ".sam": ("bioinformatics", "Sequence Alignment/Map", "pysam",
             "mapping rate, MAPQ distribution, read length"),
    ".bam": ("bioinformatics", "Binary Alignment/Map", "pysam",
             "mapping rate, MAPQ distribution, coverage profile"),
    ".vcf": ("bioinformatics", "Variant Call Format", "pysam, cyvcf2",
             "variant density, Ti/Tv ratio, genotype missingness"),
    ".bed": ("bioinformatics", "Genomic feature intervals", "pandas, pybedtools",
             "interval count, length distribution, chromosome coverage"),
    ".gff": ("bioinformatics", "General Feature Format", "pandas, gffutils",
             "feature-type counts, attribute completeness"),
    ".gtf": ("bioinformatics", "Gene Transfer Format", "pandas, gffutils",
             "feature-type counts, gene/transcript counts"),
    ".tif": ("microscopy", "TIFF image", "tifffile, aicsimageio",
             "dimension check (X,Y,Z,C,T), bit depth, intensity histogram"),
    ".nd2": ("microscopy", "Nikon microscopy image", "nd2reader",
             "channel/timepoint metadata, spatial calibration, intensity stats"),
    ".czi": ("microscopy", "Zeiss microscopy image", "aicsimageio",
             "channel/timepoint metadata, spatial calibration, intensity stats"),
    ".dcm": ("microscopy", "DICOM medical image", "pydicom",
             "patient/study metadata check, pixel array range, slice count"),
    ".nii": ("microscopy", "NIfTI neuroimaging volume", "nibabel",
             "voxel dimensions, affine/orientation check, intensity histogram"),
    ".fid": ("spectroscopy", "Raw NMR free induction decay", "nmrglue",
             "signal-to-noise estimate, time-domain length check"),
    ".mzml": ("spectroscopy", "Mass spectrometry (mzML)", "pymzml, pyteomics",
              "spectrum count, m/z range, total ion current profile"),
    ".jdx": ("spectroscopy", "JCAMP-DX spectrum", "jcamp",
             "spectral range, resolution, baseline noise estimate"),
    ".spc": ("spectroscopy", "Galactic SPC spectrum", "spc_spectra",
             "spectral range, peak count"),
    ".mgf": ("proteomics", "Mascot Generic Format spectra", "pyteomics",
             "spectrum count, precursor m/z distribution"),
    ".pepxml": ("proteomics", "Peptide search results", "pyteomics",
                "identification count, score/FDR distribution"),
    ".mztab": ("proteomics", "Standardized MS results", "pyteomics",
               "identification/quantification completeness"),
    ".csv": ("general", "Delimited tabular data", "pandas",
             "shape, dtypes, null profile, summary statistics"),
    ".tsv": ("general", "Tab-delimited tabular data", "pandas",
             "shape, dtypes, null profile, summary statistics"),
    ".xlsx": ("general", "Excel workbook", "pandas",
              "shape, dtypes, null profile, summary statistics"),
    ".xls": ("general", "Excel workbook (legacy)", "pandas",
             "shape, dtypes, null profile, summary statistics"),
    ".json": ("general", "Structured records (JSON)", "pandas, json",
              "record count, key completeness, nesting depth"),
    ".parquet": ("general", "Columnar tabular data", "pandas",
                 "shape, dtypes, null profile, summary statistics"),
    ".npy": ("general", "NumPy array", "numpy",
             "shape, dtype, value range, NaN/Inf check"),
    ".hdf5": ("general", "Hierarchical Data Format", "h5py",
              "dataset tree, per-dataset shape/dtype"),
    ".h5": ("general", "Hierarchical Data Format", "h5py",
            "dataset tree, per-dataset shape/dtype"),
    ".mat": ("general", "MATLAB data file", "scipy.io",
             "variable listing, shape/dtype per variable"),
    ".nc": ("general", "NetCDF gridded data", "xarray, netCDF4",
            "dimension/coordinate check, variable summary"),
}

TABULAR_EXTENSIONS = {".csv", ".tsv", ".xlsx", ".xls", ".json", ".parquet"}


def get_extension(path: str) -> str:
    name = path.lower()
    for compound in (".ome.tiff", ".ome.tif"):
        if name.endswith(compound):
            return compound
    return os.path.splitext(name)[1]


def detect(path: str):
    ext = get_extension(path)
    info = FORMAT_LOOKUP.get(ext)
    return ext, info


def print_detection(ext: str, info) -> None:
    if info is None:
        print(f"Extension: {ext or '(none)'}")
        print("Category:  UNCLASSIFIED — not in references/scientific_format_categories.md")
        print("Action:    confirm the producing tool/instrument before choosing a library.")
        return
    category, format_name, libraries, eda_approach = info
    print(f"Extension:        {ext}")
    print(f"Category:         {category}")
    print(f"Format:           {format_name}")
    print(f"Recommended libs: {libraries}")
    print(f"EDA approach:     {eda_approach}")


def load_tabular(path: str) -> pd.DataFrame:
    ext = get_extension(path)
    if ext == ".parquet":
        return pd.read_parquet(path)
    elif ext in (".xlsx", ".xls"):
        return pd.read_excel(path)
    elif ext == ".tsv":
        return pd.read_csv(path, sep="\t")
    elif ext == ".json":
        return pd.read_json(path)
    else:
        return pd.read_csv(path)


def profile_tabular(df: pd.DataFrame) -> None:
    print(f"\nShape:  {df.shape[0]:,} rows x {df.shape[1]} columns")
    print(f"Memory: {df.memory_usage(deep=True).sum() / 1_048_576:.2f} MB")

    print("\nPer-column profile:")
    profile = pd.DataFrame({
        "dtype": df.dtypes,
        "null_pct": (df.isna().mean() * 100).round(2),
        "unique": df.nunique(),
    })
    print(profile.to_string())

    numeric = df.select_dtypes(include=np.number)
    if not numeric.empty:
        print("\nSummary statistics (numeric columns):")
        print(numeric.describe().T.to_string())


def route(path: str) -> None:
    ext, info = detect(path)
    print_detection(ext, info)

    if ext in TABULAR_EXTENSIONS and os.path.exists(path):
        try:
            df = load_tabular(path)
            profile_tabular(df)
        except Exception as e:
            print(f"\nCould not load tabular file for profiling: {e}")
    elif ext == ".npy" and os.path.exists(path):
        arr = np.load(path)
        print(f"\nShape: {arr.shape}, dtype: {arr.dtype}")
        print(f"Range: [{np.nanmin(arr)}, {np.nanmax(arr)}]")
        print(f"NaN count: {np.isnan(arr).sum() if np.issubdtype(arr.dtype, np.floating) else 0}")
    elif info is not None and info[0] != "general":
        print("\nThis category requires a specialized library (see above) that is "
              "outside this skill's dependency footprint — apply the suggested "
              "EDA approach using that library.")


def main():
    parser = argparse.ArgumentParser(
        description="Detect scientific file format and profile it if tabular/general.")
    parser.add_argument("--input", required=True, help="Path to the data file")
    args = parser.parse_args()
    route(args.input)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("=== Demo: format detection across categories ===\n")
        for demo_ext in (".fastq", ".pdb", ".nd2", ".mzml", ".csv"):
            print_detection(demo_ext, FORMAT_LOOKUP.get(demo_ext))
            print()

        print("=== Demo: live profile of a synthetic CSV ===")
        rng = np.random.default_rng(0)
        demo_path = "/tmp/_scientific_eda_demo.csv"
        demo = pd.DataFrame({
            "sample_id": range(150),
            "concentration_uM": rng.normal(10, 3, 150),
            "assay_plate": rng.choice(["P1", "P2", "P3", None], 150),
            "measured_at": pd.date_range("2024-01-01", periods=150, freq="h"),
        })
        demo.loc[::15, "concentration_uM"] = None
        demo.to_csv(demo_path, index=False)
        route(demo_path)
        os.remove(demo_path)
    else:
        main()
