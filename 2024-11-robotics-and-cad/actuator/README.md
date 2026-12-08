# hinged-ramp actuator study

this is a new, standalone agent-built geometry exercise inspired by a first-year individual inventor drawbridge-style ramp project. it is not the original cad, does not reconstruct it, and uses arbitrary toy dimensions only.

## model

in a planar side view, the ramp rotates about the origin. its actuator pin is a fixed distance `r` from the hinge; the base pin is fixed at `(x, y)`. the script sweeps ramp angle and exports actuator length plus the signed derivative `dL/dtheta`. by virtual work, `dL/dtheta` is the signed effective moment arm: actuator force times this value gives hinge torque, under the idealized rigid, frictionless, quasi-static model. angles are degrees in inputs/csv; derivative is metres per radian.

this is geometry only: no dimensions from the original, material strength, actuator force limits, ramp/ground collision, joints, compliance, or end stops are represented. a zero moment arm indicates a dead-center pose in this ideal model. the geometry can also become undefined if both actuator pins coincide.

## run

```sh
python3 actuator_study.py
python3 -m unittest -v
```

defaults are illustrative: 1.0 m ramp-pin radius, base pin `(0.35, -0.35)` m, and angles 0–70 degrees in 2-degree steps. default outputs are `actuator_sweep.csv` and `actuator_sweep.svg` in the current directory. override toy geometry or output paths, for example:

```sh
python3 actuator_study.py --radius 1.2 --anchor-x 0.4 --anchor-y -0.5 --csv sweep.csv --svg sweep.svg
```

## exercise

1. inspect the csv and identify where actuator length is shortest and where the absolute moment arm is smallest.
2. change the base-pin location and compare how the moment-arm curve changes; explain any sign change.
3. choose a plausible angle interval and propose a base-pin position that avoids near-dead-center poses over that interval. state the geometric trade-offs; do not treat this as a strength or safety validation.

## tests

the tests check constant actuator length and zero moment arm with the base pin at the hinge, a collinear dead-center pose, agreement with a finite-difference derivative, sweep/output behavior, and invalid or coincident geometry.
