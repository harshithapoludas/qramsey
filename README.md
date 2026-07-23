# Approximate Anticliques in Operator Systems

This repository contains the computational materials for the study **Approximate Anticliques in Operator Systems: A Computational Study of Near-Scalar Compression Beyond Exact Quantum Error Correction**.

## Contents

- `construction.py` constructs the structured family \(S=\Delta^\perp\) and generates a normalized Hermitian basis.
- `generate_all_figures.py` regenerates all seven manuscript figures and the separate legend-only files.
- `figures/` is created when the figure script is run.
- `plot_legends/` is created when the figure script is run.

## Requirements

Python 3.10 or later with NumPy, pandas, Matplotlib, and SciPy.

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Reproduce the figures

```bash
python3 generate_all_figures.py
```

The script saves 300 dpi PNG files and vector PDF files in `figures/`, with separate legend-only PNG files in `plot_legends/`.

## Methodological note

The reported numerical minima are finite-search upper bounds on the true optimum. In particular, the structured \(k=2\) case has an exact anticlique even when the random search returns a positive value.

## Author

Harshitha Poludas  
Poolesville High School  
hpoludas@gmail.com
