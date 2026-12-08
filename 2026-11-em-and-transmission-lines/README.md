# Electromagnetics and transmission lines

ELECENG 3FK4 coursework combining bench observations with analytical and MATLAB work, October 2026. In the Faraday and Lenz lab, a falling magnet slowed inside a copper collar, and LEDs flashed as the magnet entered and left a coil. Oscilloscope captures showed a positive then negative induced-voltage pulse for one magnet orientation, about +2.91 V and -3.31 V, separated by 53.2 ms. Reversing the magnet reversed pulse order; the recorded peaks were -2.80 V and +3.58 V, separated by 53.8 ms. These are measurements from the lab report. The predicted 0.707 peak-voltage ratio for a 15 cm versus 30 cm drop was not verified because the waveform images did not identify the drop heights.

The Maxwell's equations assignment worked through a lossless plane wave and plotted the fields in MATLAB. For the stated material constants and 10^10 rad/s angular frequency, the calculation gives a phase constant of 316.23 rad/m, a magnetic-field amplitude of 3.1623 × 10^-5 T, and a 1.987 cm wavelength. The transmission-line assignment used a 2 m lossless line with a 50 Ω characteristic impedance, 100 Ω source, and 200 Ω load. Its analytical model and MATLAB plots give a 26.67 V load-voltage magnitude at 25 MHz and 40 V at 50 MHz. These are calculated model results, not bench measurements.

The earlier EM I work was also numerical: I used a midpoint sum in MATLAB to approximate the electric field from a finite line charge, then added the two point-charge contributions.

## Run a separate check

`python3 line_demo.py` uses different line parameters from the assignment. It compares the lossless line equation with a sum of repeated reflections at 151 frequencies, then checks that a matched load has a flat voltage magnitude. The demo uses only the Python standard library.

Skills: MATLAB field plots, phasors, transmission-line modelling and oscilloscope measurements.
