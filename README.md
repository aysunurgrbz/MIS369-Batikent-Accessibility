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

Alternative cluster numbers from K = 1 to K = 10 were evaluated using the Elbow Method. The final model consists of four accessibility clusters (K = 4).

## Cluster Distribution

| Cluster | Accessibility Profile | Grid Cells | Share (%) |
|---|---|---:|---:|
| 0 | Very High Joint Accessibility | 96 | 44.44 |
| 1 | Green Space Dominant
