# Joint Accessibility of Parks and Public Transportation in Batikent, Ankara

## Project Information

- University: Ankara Science University
- Department: Business Administration
- Course: MIS369 – AI-Enhanced Geographic Information Systems
- Academic Year: 2026–2027 Fall Semester

## Project Overview

This project investigates the joint accessibility of parks and public transportation in Batikent, Ankara, by integrating Geographic Information Systems (GIS) and machine learning.

## Methodology

- Vector-based accessibility analysis
- Pedestrian network analysis
- Raster-based accessibility analysis (30 × 30 m)
- Grid-based spatial analysis (250 × 250 m)
- K-Means clustering
- Model validation

## K-Means Clustering

A total of 216 grid cells were analysed using five variables:

- Green space area percentage
- Bus stop density
- Green space accessibility percentage
- Bus stop accessibility percentage
- Joint accessibility percentage

The final model consists of four accessibility clusters (K = 4).

## Main Findings

| Indicator | Reported Result |
|---|---:|
| Vector-based joint accessibility | 90.19% |
| Raster-based joint accessibility | 89.88% |
| Pedestrian network joint accessibility | 87.40% |
| Number of grid cells | 216 |
| Number of clusters | 4 |
| Low-accessibility grid cells | 22 |
| Silhouette Score | 0.6303 |
| WCSS | 221.4815 |

## Python Code

[KMeans_Analysis_V2.py](KMeans_Analysis_V2.py)

The script includes logarithmic transformation, Z-score standardisation, K-Means clustering, cluster summaries, WCSS calculation, Silhouette Score calculation and comparison with stored cluster assignments.

## Software and Data Sources

- QGIS
- Python
- Microsoft Excel
- OpenStreetMap

## Reproducibility

The Python script was reconstructed from the original QGIS console history. It is designed to run within the QGIS Python environment and requires the corresponding project layer and attribute fields. The script operates in read-only mode.

The results listed above are the results reported in the final project report.

## Academic Purpose

This repository was created to document the analytical workflow and provide access to the Python code used in the MIS369 final project.
