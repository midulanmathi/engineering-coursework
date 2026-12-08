# C++ data structures and operation timings

**Data-structures coursework · 2026**

The question was which list made sense for the body of a Snake game. Putting a segment at the head of an array means shifting everything over. In my lab timings, that operation went from 0.000051 ms with 10 elements to 0.878154 ms with 327,680. The linked versions stayed much flatter. The singly linked list hit the opposite problem: removing the tail meant walking to the second-last node. At 327,680 elements that took 0.459046 ms, against 0.000133 ms for the doubly linked list.

The trend matters more than those fractions of a millisecond. These were timings on one setup, and a normal game probably wouldn't notice the difference. I didn't rerun the original benchmark for this writeup.

Later labs covered a binary search tree and open-addressed hash tables with linear probing, quadratic probing and double hashing. The timings above are only for the lists.

## run it

[new C++ hash-table benchmark](probing/): at 95% load, linear probing averaged about 75 probes on a miss; double hashing averaged about 11. that's for this fixed workload. it's a probe count, not a runtime claim.

skills: C++, pointer manipulation, open addressing, asymptotic analysis and microbenchmarking.
