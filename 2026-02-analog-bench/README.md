# analog circuits on the bench

**joint laboratory case study · ELECENG 2CJ4 · Winter 2026**

the ideal op-amp calculation said 15.68 V. on the bench, the output stopped at 13.47 V on a 15 V supply. at lower gain, the same lab setup got much closer to the model: 7.307 V measured against 7.27 V predicted, and 7.303 V after we added a 10 kΩ load. that first run used 10 kΩ in the feedback path and 22 kΩ from the inverting input to ground.

we also tested a Schmitt trigger over four reference-voltage and resistor combinations. for the 2 V reference and 10 kΩ / 10 kΩ feedback network, the predicted hysteresis gap was 5.00 V and the measured gap was 5.45 V. with 22 kΩ / 4.7 kΩ, the predicted and measured gaps were 1.76 V and 2.16 V.

the results highlight where ideal models were useful and where supply limits, component tolerances, wiring, and measurement precision mattered. these are partner-lab measurements from the submitted reports, not independently repeated results.

## run it

[Schmitt trigger sweep](schmitt/): a separate Python model that switches at different input voltages depending on which rail the output is on. six tests cover the thresholds and state. no new scope measurements.

skills: op-amp analysis, resistor selection, waveform measurement, and checking where the ideal model stops working.
