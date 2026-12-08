# FPGA logic labs

At a 100 kHz clock, the four counter outputs measured 50, 25, 12.5 and 6.25 kHz. That was on a DE10-Lite, not a simulation. These are my COMPENG 2DI4 lab notes from October and November 2026.

Lab 3 covered an XOR lamp controller, a 3-to-8 one-hot decoder, an active-low seven-segment display driver, and a four-bit ripple-carry adder. The recorded board checks matched the truth tables. For the adder, all nine documented input cases matched, including `1111 + 0001 + 0 = 1 0000` and `1111 + 1111 + 1 = 1 1111`.

Lab 4 also used a circular shift register and an SST39VF010 EEPROM as a binary-to-BCD lookup table. Six tested addresses produced the expected outputs. In the timing check, the feedback circuit oscillated with a period of 54.7 ns. Half of that, 27.35 ns, estimates the average delay across the two transitions. It isn't a direct measurement of either edge.

## run it

- [up/down counter](demo/): 69 sim checks for wrap, hold and reset.
- [BCD timer + broken-carry test](bcd/): a new RTL follow-up. the checker passes the good design and catches the intentionally broken one at `09 → 10`.

neither sim validates the board timing above.

Skills: Verilog, Quartus, MAX 10 bring-up, truth-table checks, oscilloscope timing and a self-checking testbench.
