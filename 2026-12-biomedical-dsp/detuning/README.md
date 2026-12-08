# notch detuning

Run `matlab -batch "run('notch_detuning.m')"` to compare the 56–64 Hz FIR
bandstop with a narrow 60 Hz IIR notch as an interference tone drifts.
The script checks generated time-domain results against each filter's
frequency response, plots rejection versus drift, and reports delay at the
preserved 10 Hz component. The FIR rejects a wider drift range but adds
320 ms linear-phase delay; the IIR is much narrower and has shorter delay.

Exercise: change the IIR pole radius `r` (try `0.90` and `0.99`), rerun,
and explain how notch width and settling time change. Keep the generated
signal and measurement window long enough for the modified IIR to settle.

Follow-up: test slow frequency drift in a time-varying tone and discuss
when a fixed notch's time-invariant response no longer predicts its output.
