# Counter simulation

This is a standalone follow-up to the sequential-logic lab, not the lab submission or its board design. It adds an up/down input and emits a one-cycle pulse when the count wraps in either direction.

From this folder, with Icarus Verilog installed:

```sh
build=$(mktemp -d)
iverilog -g2012 -s counter_tb -o "$build/counter" counter.v counter_tb.v
vvp "$build/counter"
```

The testbench checks every count through a full cycle in both directions, plus enable hold, reset priority and the wrap pulse. This checks RTL behavior, not timing or pin assignments on the DE10-Lite.
