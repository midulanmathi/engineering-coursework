# does the checker catch a broken carry?

new simulation follow-up to the FPGA lab, based on ryuk's verification suggestion. the lab used EEPROM as a BCD lookup table; this version uses RTL to count `00` through `59`. it emits a tick every `DIV` **enabled** clock cycles. pausing the count doesn't reset the divider.

```sh
sh test.sh
```

requires Icarus Verilog. the testbench checks every simulated cycle against an integer model, including `09 → 10`, `59 → 00`, reset, and seeded random pauses. tested divisors: `1`, `2`, `7`, `16`. then the script intentionally breaks the decade carry in a temporary copy. the checker must catch `00` where it expected `10`. a fatal line at the end is expected **only for the mutant**.

this is behavior sim. no board timing or synthesis claim.

## try next

break the divider instead of the carry. predict the first cycle that should fail before you run it. then add a test for reset partway through a divider period and explain what should happen to the next tick.
