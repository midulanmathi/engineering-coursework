# engineering coursework

stuff i built, measured, or modelled while studying electrical + biomedical engineering at McMaster. each folder has the original coursework notes and a separate agent-built follow-up, w/ a run command and an exercise.

## start here

- **hardware:** [FPGA bench notes](2026-10-fpga-logic/) · [run the BCD sim + broken-carry test](2026-10-fpga-logic/bcd/)
- **signals:** [FIR vs. IIR](2026-12-biomedical-dsp/) · [see what happens when the notch drifts](2026-12-biomedical-dsp/detuning/)
- **code:** [Snake in C++](2025-12-snake-cpp/) · [run the movement tests](2025-12-snake-cpp/movement/) · [hash-table benchmark](2026-07-cpp-data-structures/probing/)
- **analog:** [bench measurements](2026-02-analog-bench/) · [run the Schmitt trigger sweep](2026-02-analog-bench/schmitt/)
- **CAD:** [first-yr. ramp design](2024-11-robotics-and-cad/) · [sweep the actuator geometry](2024-11-robotics-and-cad/actuator/)

- **EM:** [transmission-line notes + run commands](2026-11-em-and-transmission-lines/)

## in order

| when | work | what to look for |
| --- | --- | --- |
| Nov 2024 | [robotics + CAD](2024-11-robotics-and-cad/) | a drawbridge-style ramp and a barcode-driven robot arm |
| Dec 2025 | [Snake in C++](2025-12-snake-cpp/) | what broke when one food item became a list |
| Jan–Feb 2026 | [analog bench](2026-02-analog-bench/) | the op-amp said 15.68 V on paper; the bench said 13.47 V |
| Jul–Aug 2026 | [C++ data structures](2026-07-cpp-data-structures/) | where arrays and linked lists actually diverged |
| Oct–Nov 2026 | [FPGA logic](2026-10-fpga-logic/) | board measurements, BCD, and a separate Verilog testbench |
| Oct–Nov 2026 | [fields + transmission lines](2026-11-em-and-transmission-lines/) | a coil on the scope and two ways to model reflections |
| Dec 2026 | [biomedical DSP](2026-12-biomedical-dsp/) | two filters knocked down 50 Hz; one was order 300, the other order 8 |
