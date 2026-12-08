# schmitt trigger bench extension

this agent-built follow-up extends the existing analog project. it is not part of the original project and contains no new bench measurements.

## run

from this folder, run:

```sh
python3 schmitt.py
python3 -m unittest -v
```

## model

the positive-input node is `v+ = (1 - beta) vin + beta vout`. while low, the output switches high when `v+` exceeds `v_reference`; while high, it switches low when `v+` falls below it. the input thresholds are:

```text
rising  = (v_reference - beta * v_low) / (1 - beta)
falling = (v_reference - beta * v_high) / (1 - beta)
width   = beta * (v_high - v_low) / (1 - beta)
```

`beta` is the fraction of output fed back to the comparator input. the two output levels can differ, as they often do on a real bench. this model does not estimate component tolerances, slew rate, noise, or measured hardware behavior.

## exercises

1. change `beta` to `0.3` in `demo()`. predict both thresholds and the hysteresis width before running the script. explain why the width changes.
2. keep `beta` fixed and make `v_low` less negative while leaving `v_high` unchanged. predict which threshold moves, then test it. use the sweep with inputs inside the hysteresis band to explain why the same input can produce two different outputs.

## historical project values

the original project reports 15.68 v ideal and 13.47 v on the bench for non-inverting amplifier clipping. its schmitt-trigger gaps are 5 v and 1.76 v predicted, and 5.45 v and 2.16 v measured. these are historical project results, not outputs from this model or newly collected data.
