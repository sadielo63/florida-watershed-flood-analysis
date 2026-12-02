# Florida Watershed & FEMA Flood-Zone Analysis

### Geospatial Analysis | ArcGIS Pro | ArcPy | Flood Hazard Assessment

## Project Overview

This project examines the distribution and composition of FEMA-designated flood hazard zones across two watersheds in Florida. Using ArcGIS Pro and Python (ArcPy), I developed a geoprocessing workflow to quantify flood-zone areas, summarize their distribution, and compare flood hazard classifications between watershed boundaries.

The analysis demonstrates how GIS automation and spatial analysis can be used to evaluate the geographic distribution of flood hazard designations.

## Research Objectives

- Compare FEMA flood-zone composition across two Florida watersheds.
- Quantify the area occupied by individual flood hazard classifications.
- Calculate the percentage of each watershed represented by different flood zones.
- Explore differences in flood hazard distributions between watersheds.

## Data Sources

| Dataset | Description |
|---|---|
| HUC-12 Watershed Boundaries | Hydrologic watershed boundaries |
| FEMA Flood Hazard Data | FEMA-designated flood hazard classifications |

## Methodology

The analysis followed a series of geoprocessing and spatial summarization steps:

1. **Study Area Definition:** Selected two Florida watersheds using HUC-12 boundaries.
2. **Spatial Overlay:** Clipped FEMA flood hazard polygons to the watershed boundaries.
3. **Area Calculation:** Calculated flood-zone polygon areas in square kilometers.
4. **Statistical Summarization:** Aggregated flood-zone areas by classification.
5. **Comparative Analysis:** Calculated the proportional distribution of flood-zone classifications within each watershed.
6. **Visualization:** Prepared maps and summary outputs to communicate spatial patterns.

## Python & ArcPy Implementation

The analysis was automated using Python and the ArcPy site package, with the script developed in PyScripter.

The workflow uses ArcGIS geoprocessing tools and data access cursors to process FEMA flood hazard polygons, calculate geodesic areas, summarize flood-zone distributions, and generate a comparative output table.

### Script: `flood_zone_comparison.py`

The script performs the following operations:

- Calculates the total area of each watershed in square kilometers.
- Clips FEMA flood hazard polygons to individual watershed boundaries.
- Calculates geodesic area for each clipped flood-zone polygon.
- Summarizes flood-zone areas by FEMA classification (`FLD_ZONE`).
- Calculates the percentage of each watershed occupied by each flood zone.
- Generates a comparison table containing area, percentage, and difference calculations between the two watersheds.

### Input Parameters

| Parameter | Description |
|---|---|
| 0 | Output workspace geodatabase |
| 1 | Watershed A feature layer |
| 2 | Watershed B feature layer |
| 3 | FEMA flood hazard zone feature layer |

### Output

The primary output is a geodatabase table named `floodZoneComparison`, containing:

- FEMA flood-zone classification
- Area within Watershed A and Watershed B (km²)
- Difference in flood-zone area (km²)
- Percentage of each watershed occupied by each flood zone
- Difference in percentage between watersheds

### Software & Libraries

- Python
- ArcPy
- ArcGIS Pro
- PyScripter
- 
## Technical Skills

- ArcGIS Pro
- Python / ArcPy
- Spatial overlay and geoprocessing
- Area calculations and spatial statistics
- Attribute table management
- GIS automation
- Environmental hazard mapping

## Project Structure

```text
florida-watershed-flood-analysis/
├── README.md
├── scripts/
├── figures/
├── outputs/
└── documentation/
```

## Results & Visualizations


## Results & Visualizations

### FEMA Flood-Zone Comparison

The final analysis compares the spatial distribution of FEMA flood hazard classifications across two Florida watersheds.

![FEMA Flood Zone Comparison](figures/fema_flood_zone_comparison.png)

### Key Findings

- Watershed B contained approximately 18.89 km² more AE flood-zone area than Watershed A.
- Watershed A contained approximately 17.30 km² more VE flood-zone area.
- Flood Zone X represented approximately 36.84% of Watershed A and 33.17% of Watershed B.
- The analysis identified differences in the spatial composition of flood hazard classifications between the two watersheds.

The comparison table was generated programmatically using ArcPy, summarizing flood-zone area and percentage differences for each classification.


## Limitations

FEMA flood hazard classifications represent mapped flood hazard designations and should not be interpreted as a complete prediction of flood occurrence or individual property-level risk.

## Future Development

Potential extensions include incorporating additional environmental variables, comparing flood hazard distributions across additional watersheds, and developing interactive web maps for communicating results.

---

*This project was completed as part of geospatial and environmental GIS coursework.*
