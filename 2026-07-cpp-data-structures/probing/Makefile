CXX ?= c++
CXXFLAGS ?= -std=c++17 -Wall -Wextra -Wpedantic -O2

.PHONY: run clean

run: probe_compare
	./probe_compare

probe_compare: main.cpp
	$(CXX) $(CXXFLAGS) main.cpp -o probe_compare

clean:
	rm -f probe_compare
