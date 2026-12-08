# probing comparison

This small c++17 program compares linear probing with double hashing in an open-addressed set. It reports measured probes per operation at four load factors. The fixed seed and query sets make each run reproducible; probe counts are averages over the listed workload, not asymptotic guarantees.

Run the checks and comparison from this directory:

```sh
c++ -std=c++17 -Wall -Wextra -Wpedantic -O2 main.cpp -o probe_compare && ./probe_compare
```

The self-tests cover duplicate inserts, successful and missing lookups, keys sharing a primary bucket, and operations on a full table. The table uses prime capacities for the benchmark and tests, so the double-hash stride is relatively prime to the capacity.

## technical takeaway

Linear probing has a simple access pattern but clusters adjacent occupied slots. Double hashing changes the step for each key and can reduce those clusters, though it still performs a finite number of probes and does not win for every workload. Compare the reported probe counts rather than treating either method as universally faster.

## exercise

Change the capacity and load-factor list, then add a workload where many keys share one primary bucket. Predict how each method's probe counts will change before running it. Keep the seed fixed so runs remain comparable.
