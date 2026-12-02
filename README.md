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

*Maps, summary tables, and analytical findings will be added here.*

## Limitations

FEMA flood hazard classifications represent mapped flood hazard designations and should not be interpreted as a complete prediction of flood occurrence or individual property-level risk.

## Future Development

Potential extensions include incorporating additional environmental variables, comparing flood hazard distributions across additional watersheds, and developing interactive web maps for communicating results.

---

*This project was completed as part of geospatial and environmental GIS coursework.*
