# README

## Description

This repository contains two Python scripts for the analysis of a PAM (Pulse Amplitude Modulation) signal and its spectral properties.

### merosA.py
**What it does:**
- Converts a binary bit sequence to symbols using the Gray code.
- Generates and plots a PAM waveform using a triangular pulse as the basic pulse shape.
- Utilizes the numpy and matplotlib libraries for numerical processing and visualization.

### merosB.py
**What it does:**
- Computes the spectrum (FFT) and the power spectral density of the waveform produced in merosA.py.
- Compares the mathematical and numerical spectra.
- Visualizes the results in plots using matplotlib.

---

## How to Run

Python 3 is required (Python 2 is not supported).

1. Make sure you have the required libraries:
    ```bash
    pip install numpy matplotlib
    ```
2. To run either script, use:
    ```bash
    python merosA.py
    ```
    or
    ```bash
    python merosB.py
    ```

## Notes
- You can modify the input binary sequence or parameters inside the scripts for different scenarios.
- Plots and results will display in a matplotlib window.
