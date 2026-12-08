# FIR vs. IIR on biomedical signals

IBEHS 3A03, December 2026 · team coursework

Both EEG filters knocked down the 50 Hz interference. The FIR took order 300 and gave us a fixed delay; the IIR did it at order 8, with more passband variation and a delay that depended on frequency. We ran the same FIR-vs.-IIR comparison on vertical ground-reaction force and blood-flow velocity.

The analysis used the exported coefficients, not the settings shown in the Filter Designer UI. For the IIR, that meant applying each second-order section and its scale factor. For the FIR, it meant checking tap symmetry and reporting the delay instead of quietly shifting the result to line up with the input. We also kept the filter-response measurement separate from the FFT of a finite recording. A filter can have a deep notch even when energy leaks into the neighboring FFT bins.

| Signal | FIR order / worst stopband gain | IIR order / worst stopband gain |
| --- | ---: | ---: |
| EEG | 300 / −52.04 dB | 8 / −50.15 dB |
| Ground-reaction force | 260 / −47.01 dB | 10 / −38.00 dB |
| Blood-flow velocity | 250 / −37.93 dB | 10 / −42.00 dB |

These are the highest gains in the specified stopbands, not the percentage of noise removed from the recordings. All six values were reproduced from the submitted package in MATLAB R2024b.

## Run the small demo

```sh
matlab -batch demo
```

Run from this folder with MATLAB and Signal Processing Toolbox. The demo uses two generated tones, not the recordings or filters from the assignment. It checks that both filters preserve the 10 Hz tone and reject the 60 Hz tone by at least 35 dB after startup. The FIR output is left causal so the delay stays visible.

![FIR and IIR frequency responses and filtered waveforms from the generated two-tone input](comparison.png)

Skills: MATLAB, FIR and IIR design, second-order sections, spectrum analysis, and checking numerical results against the design targets.
