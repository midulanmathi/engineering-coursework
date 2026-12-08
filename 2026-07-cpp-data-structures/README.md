# C++ data structures and operation timings

**data-structures coursework · 2026**

the question was which list made sense for the body of a Snake game. putting a segment at the head of an array means shifting everything over. in my lab timings, that operation went from 0.000051 ms with 10 elements to 0.878154 ms with 327,680. the linked versions stayed much flatter. the singly linked list hit the opposite problem: removing the tail meant walking to the second-last node. at 327,680 elements that took 0.459046 ms, against 0.000133 ms for the doubly linked list.

the trend matters more than those fractions of a millisecond. these were timings on one setup, and a normal game probably wouldn't notice the difference. i didn't rerun the original benchmark for this writeup.

later labs covered a binary search tree and open-addressed hash tables with linear probing, quadratic probing and double hashing. the timings above are only for the lists.

## run it

[new C++ hash-table benchmark](probing/): at 95% load, linear probing averaged about 75 probes on a miss; double hashing averaged about 11. that's for this fixed workload. it's a probe count, not a runtime claim.

skills: C++, pointer manipulation, open addressing, asymptotic analysis and microbenchmarking.
