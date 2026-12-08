# FIR vs. IIR on biomedical signals

IBEHS 3A03, December 2026 · team coursework

both EEG filters knocked down the 50 Hz interference. the FIR took order 300 and gave us a fixed delay; the IIR did it at order 8, with more passband variation and a delay that depended on frequency. we ran the same FIR-vs.-IIR comparison on vertical ground-reaction force and blood-flow velocity.

the analysis used the exported coefficients, not the settings shown in the Filter Designer UI. for the IIR, that meant applying each second-order section and its scale factor. for the FIR, it meant checking tap symmetry and reporting the delay instead of quietly shifting the result to line up with the input. we also kept the filter-response measurement separate from the FFT of a finite recording. A filter can have a deep notch even when energy leaks into the neighboring FFT bins.

| Signal | FIR order / worst stopband gain | IIR order / worst stopband gain |
| --- | ---: | ---: |
| EEG | 300 / −52.04 dB | 8 / −50.15 dB |
| Ground-reaction force | 260 / −47.01 dB | 10 / −38.00 dB |
| Blood-flow velocity | 250 / −37.93 dB | 10 / −42.00 dB |

these are the highest gains in the specified stopbands, not the percentage of noise removed from the recordings. all six values were reproduced from the submitted package in MATLAB R2024b.

## run the small demo

```sh
matlab -batch demo
```

run from this folder with MATLAB and Signal Processing Toolbox. the demo uses two generated tones, not the recordings or filters from the assignment. it checks that both filters preserve the 10 Hz tone and reject the 60 Hz tone by at least 35 dB after startup. the FIR output is left causal so the delay stays visible.

![FIR and IIR frequency responses and filtered waveforms from the generated two-tone input](comparison.png)

## what if the interference drifts?

[new MATLAB sweep](detuning/) · [plot](detuning/notch_detuning.png). at 62 Hz the wider FIR gave about 30 dB of rejection; the narrow IIR gave about 4 dB. the FIR cost 320 ms in delay, vs. 0.24 ms local group delay at 10 Hz for the IIR. same generated inputs, no new recordings.

skills: MATLAB, FIR and IIR design, second-order sections, spectrum analysis, and checking numerical results against the design targets.
