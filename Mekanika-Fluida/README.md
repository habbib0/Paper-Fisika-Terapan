# Torricelli Fluid Simulation

## Overview
Numerical and analytical simulation of Torricelli's law using Python and GNUplot.

## Project Objectives
- Analyze water height.
- Analyze fluid velocity.
- Analyze fluid discharge.
- Validate simulation results using RMSE.

## Tools
- Python
- GNUplot
- Visual Studio Code

## Simulation Results

### Water Height
![Height](figures/A1_Height.png)

### Fluid Velocity
![Velocity](figures/A2_Velocity.png)

### Discharge
![Discharge](figures/A3_Discharge.png)

### Validation
![Validation](figures/Validation.png)

### RMSE
![RMSE](figures/RMSE.png)

## MATLAB Cross-Validation

The Torricelli fluid simulation is independently implemented in MATLAB to verify the numerical results obtained from Python.

The validation covers 12 simulation tests:
- Group A: Effect of outlet diameter.
- Group B: Effect of initial water height.
- Group C: Effect of discharge coefficient.

The numerical solutions are compared with the analytical solution of Torricelli's Law using the Root Mean Square Error (RMSE).

### Validation Results

- Minimum RMSE: 0.001361 cm.
- Maximum RMSE: 0.005443 cm.
- Python and MATLAB show nearly identical numerical results.

### MATLAB Validation Graph

![MATLAB Validation](MATLAB/MATLAB_Validation.png)

### RMSE Comparison

![RMSE Comparison](MATLAB/MATLAB_RMSE.png)

### How to Run MATLAB Validation

1. Download and extract the repository.
2. Open the MATLAB folder in MATLAB.
3. Run `Torricelli_Validation.m`.
4. View the validation graphs and exported CSV results.

### MATLAB Files

- [MATLAB Source Code](MATLAB/Torricelli_Validation.m)
- [Validation Results CSV](MATLAB/MATLAB_Results.csv)

This cross-validation demonstrates computational consistency between Python, MATLAB, and the analytical model. Experimental validation is required to assess physical accuracy.