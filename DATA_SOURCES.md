# Data Sources

This file documents the public inputs used in the manuscript.

## 1. USDA NASS Quick Stats
- Purpose: county-level annual corn yield targets
- Access: https://www.nass.usda.gov/Quick_Stats/
- Notes: export county-year yield tables for Iowa; record query settings and retrieval date.

## 2. PRISM climate data
- Purpose: agro-climatic indices (e.g., tmax_mean, tmin_mean, ppt_sum, vpd_mean, gdd, heat/drought indicators)
- Access: https://prism.oregonstate.edu/
- Notes: keep scripts or GEE workflows that reproduce county-level annual features.

## 3. Landsat Collection 2 Level-2 Surface Reflectance
- Purpose: NDVI composites and county-level NDVI anomaly features
- Access: https://www.usgs.gov/landsat-missions
- Notes: document QA_PIXEL masking, scaling coefficients, windows, and county aggregation steps.

## 4. SoilGrids
- Purpose: static county-level soil covariates
- Access: https://soilgrids.org/
- Notes: list which layers are used (e.g., bulk density, pH, clay, sand, silt, SOC, CEC).

## 5. TIGER/Line shapefiles
- Purpose: county boundaries / county IDs
- Access: https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html

## Recommended practice
For every source, record:
- URL
- retrieval date
- version/product ID
- spatial and temporal coverage
- any preprocessing or filtering steps
