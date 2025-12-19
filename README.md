# Optical Multilayer Simulation with Python

This repository contains a Python script that simulates the optical behavior of dielectric multilayer thin films using the **transfer matrix method (TMM)**. The code computes wavelength-dependent refractive indices and analyzes the **reflectance (R)** and **transmittance (T)** of multilayer systems.

## Features

- Refractive index models for:
  - Titanium Dioxide (TiO₂)
  - Magnesium Fluoride (MgF₂)
  - BK7 optical glass
- Visualization of refractive index dispersion as a function of wavelength
- Construction of optical layer matrices
- Reflectance and transmittance calculations for:
  - Single-layer systems
  - Multilayer (periodic) structures
- Plots in the visible wavelength range

## Physical Model

The simulation is based on:
- Normal incidence
- Lossless dielectric materials
- Quarter-wave optical thickness design
- Transfer matrix formalism for stratified media

Each layer is described by a 2×2 characteristic matrix:

$$
M =
\begin{pmatrix}
\cos(A) & \dfrac{i}{n}\sin(A) \\
i n \sin(A) & \cos(A)
\end{pmatrix}
$$

where:

$$
A = \dfrac{2\pi n d}{\lambda}
$$


## Code Structure

- **Refractive index functions**
  - `nTiO2(wl)`
  - `nMgF2(wl)`
  - `nBK7(wl)`
- **Layer matrix function**
  - `M(wl, n, d)`
- **Reflectance calculation**
  - `R(m1, m2, N, ns)`
- **Visualization**
  - Refractive index dispersion
  - Reflectance and transmittance spectra

## Requirements

- Python 3.x
- NumPy
- Matplotlib

Install dependencies with:

```bash
pip install numpy matplotlib
exit
```

## Usage

Run the script directly

The script will generate:

- Refractive index dispersion plots for TiO₂, MgF₂, and BK7
- Reflectance and transmittance spectra for different substrate refractive indices
- Comparison between single-period and multi-period (Bragg) structures

## Example Output

3 figures are produced automatically:

- Refractive index as a function of wavelength
- Reflectance (R) and transmittance (T) in the visible range
- Increased reflectivity with increasing number of layers

## Applications

This code can be used for:

- Design of optical coatings
- Anti-reflection coatings
- Dielectric mirrors (Bragg mirrors)
- Teaching and learning thin-film optics

## Notes

- All wavelengths are expressed in micrometers (µm)
- The model assumes normal incidence
- Materials are considered lossless
- Quarter-wave optical thickness is used at the reference wavelength

## License

This repository is provided for educational and research purposes.
