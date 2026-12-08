# FPGA logic labs

at a 100 kHz clock, the four counter outputs measured 50, 25, 12.5 and 6.25 kHz. that was on a DE10-Lite, not a simulation. these are my COMPENG 2DI4 lab notes from October and November 2026.

lab 3 covered an XOR lamp controller, a 3-to-8 one-hot decoder, an active-low seven-segment display driver, and a four-bit ripple-carry adder. the recorded board checks matched the truth tables. for the adder, all nine documented input cases matched, including `1111 + 0001 + 0 = 1 0000` and `1111 + 1111 + 1 = 1 1111`.

lab 4 also used a circular shift register and an SST39VF010 EEPROM as a binary-to-BCD lookup table. six tested addresses produced the expected outputs. in the timing check, the feedback circuit oscillated with a period of 54.7 ns. half of that, 27.35 ns, estimates the average delay across the two transitions. it isn't a direct measurement of either edge.

## run it

- [up/down counter](demo/): 69 sim checks for wrap, hold and reset.
- [BCD timer + broken-carry test](bcd/): a new RTL follow-up. the checker passes the good design and catches the intentionally broken one at `09 → 10`.

neither sim validates the board timing above.

skills: Verilog, Quartus, MAX 10 bring-up, truth-table checks, oscilloscope timing and a self-checking testbench.
