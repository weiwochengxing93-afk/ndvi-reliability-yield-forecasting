# NDVI-Modulated Observation Noise for Strict County-Level Corn Yield Forecasting

Repository scaffold for the manuscript:

**“NDVI-modulated observation noise improves strict county-level corn yield forecasting”**

This repository is structured for **public release upon acceptance**. It is designed to host:
- data-source documentation,
- data processing scripts,
- model training/evaluation code,
- figure-generation scripts,
- manuscript assets,
- reproducibility metadata.

## Current release status
This repository is being prepared in advance of manuscript acceptance. Raw public input datasets are **not redistributed** here unless their licenses explicitly allow it. Instead, this repository documents where the data come from and how to recreate the processed inputs.

## Manuscript scope
- Region: Iowa, USA
- Unit: county-year (99 counties)
- Years: 1984–2024/2025 depending on source coverage
- Target: county-level corn yield forecasting
- Core idea: use leakage-safe NDVI anomalies as a **remote-sensing reliability signal** to modulate observation noise in a state-space model.

## Recommended repository workflow
1. Document data sources in `data/README.md` and `DATA_SOURCES.md`.
2. Place downloaded raw public files (or links/manifests) in `data/raw/`.
3. Run scripts in `scripts/data_processing/` to build harmonized modeling tables.
4. Run scripts in `scripts/modeling/` for training, strict forecasting, and evaluation.
5. Run scripts in `scripts/figures/` to regenerate manuscript figures.
6. Store outputs in `results/`.

## Repository layout
```text
.
├── CITATION.cff
├── .gitignore
├── README.md
├── DATA_SOURCES.md
├── REPRODUCIBILITY_CHECKLIST.md
├── environment.yml
├── requirements.txt
├── configs/
│   └── paths.example.yaml
├── data/
│   ├── README.md
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
├── docs/
│   └── release_notes.md
├── manuscript/
│   └── README.md
├── notebooks/
│   └── README.md
├── results/
│   ├── figures/
│   ├── logs/
│   ├── models/
│   └── tables/
└── scripts/
    ├── README.md
    ├── data_processing/
    │   ├── 01_build_county_climate_table.py
    │   ├── 02_build_ndvi_table.py
    │   ├── 03_build_soil_table.py
    │   └── 04_merge_model_panel.py
    ├── modeling/
    │   ├── 01_train_state_space_baseline.py
    │   ├── 02_train_ndvi_to_R.py
    │   ├── 03_strict_forecast_2018_2024.py
    │   ├── 04_compute_metrics.py
    │   └── 05_k_sweep_validation.py
    ├── figures/
    │   ├── 01_make_main_figures.py
    │   ├── 02_make_graphical_abstract_assets.py
    │   └── 03_export_submission_figures.py
    └── utils/
        └── io_utils.py
```

## What to upload to GitHub now
You can upload this scaffold immediately. Then, over time, add:
- cleaned scripts,
- environment details,
- processed data manifests,
- figure export code,
- release notes.

## Data policy
Public source datasets referenced by the manuscript include USDA NASS, PRISM, Landsat Collection 2 Level-2 SR, SoilGrids, and TIGER/Line. If redistribution is restricted or inconvenient, keep only:
- retrieval scripts,
- source links,
- checksums/manifests,
- processing code.

## Code/data release statement for manuscript systems
> Code used to reproduce the main experiments and figures will be made publicly available in this repository upon acceptance. Public input datasets are available from USDA NASS, PRISM, Landsat Collection 2 Level-2 SR, SoilGrids, and TIGER/Line, as cited in the manuscript.
