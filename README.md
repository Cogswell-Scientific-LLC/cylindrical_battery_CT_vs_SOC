# cylindrical_battery_CT_vs_SOC
This repository contains Python code for processing and plotting CT data collected by Glimpse Engineering Inc. and used in the paper "Data and processing code for "Geometric changes in cylindrical batteries as a function of state of charge".

The dataset includes metrics extracted by CT from commercially available lithium-ion and sodium-ion cycldrical batteries. The cells included two lithium-ion cells from EVE, two lithium-ion cells from Samsung SDI, and two sodium-ion cells from HAKADI. Each cell was scanned after every 5% change in SOC over the course of a charge and discharge cycle.

## Installation
This code is written in Python and the required modules are listed in `requirements.txt`. They can be installed using pip:

```pip install -r requirements.txt```

## Description
`plot_2D_delta_core_area.py` - Loads metrics from CT and plots a heatmap of delta core area.

`plot_2D_eccentricity.py` - Aligns cell cycling data with metrics from CT and plots a heatmap of can eccentricity as a function of SOC.

`plot_can_shape.py` - Makes plots of the exaggerated can shape change overlaid on a CT cross-section of the cell, and a polar plot of the cell radius as a function of theta.

`plot_grid_axial.py` - Plots a grid of every axial metric as a function of SOC for every cell.

`plot_grid_radial.py` - Plots a grid of every radial metric as a function of SOC and as a function of position for every cell.

`plot_grid_summary.py` - Summary plot of the significant results for each cell.