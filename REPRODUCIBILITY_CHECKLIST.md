# Reproducibility Checklist

## Before public release
- [ ] All scripts run from a clean environment
- [ ] Paths configurable via `configs/paths.yaml`
- [ ] No absolute local paths remain
- [ ] No private credentials included
- [ ] Manuscript figure scripts regenerate final submission figures
- [ ] Random seeds fixed where applicable
- [ ] Data source versions and retrieval dates recorded
- [ ] README updated with exact run order
- [ ] Processed outputs documented
- [ ] Public release tag created after acceptance

## Suggested run order
1. `scripts/data_processing/01_build_county_climate_table.py`
2. `scripts/data_processing/02_build_ndvi_table.py`
3. `scripts/data_processing/03_build_soil_table.py`
4. `scripts/data_processing/04_merge_model_panel.py`
5. `scripts/modeling/01_train_state_space_baseline.py`
6. `scripts/modeling/02_train_ndvi_to_R.py`
7. `scripts/modeling/03_strict_forecast_2018_2024.py`
8. `scripts/modeling/04_compute_metrics.py`
9. `scripts/modeling/05_k_sweep_validation.py`
10. `scripts/figures/01_make_main_figures.py`
