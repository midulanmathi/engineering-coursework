#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

struct Result {
    bool found;
    std::size_t probes;
};

class ProbeTable {
public:
    enum class Strategy { linear, double_hash };

    ProbeTable(std::size_t capacity, Strategy strategy)
        : slots_(capacity), strategy_(strategy) {
        if (capacity < 2) throw std::invalid_argument("capacity must be at least 2");
    }

    Result insert(std::int64_t key) {
        std::size_t index = primary(key);
        const std::size_t step = stride(key);
        for (std::size_t probes = 1; probes <= slots_.size(); ++probes) {
            Slot& slot = slots_[index];
            if (!slot.occupied) {
                slot = Slot{key, true};
                ++size_;
                return {true, probes};
            }
            if (slot.key == key) return {false, probes};
            index = (index + step) % slots_.size();
        }
        return {false, slots_.size()};
    }

    Result find(std::int64_t key) const {
        std::size_t index = primary(key);
        const std::size_t step = stride(key);
        for (std::size_t probes = 1; probes <= slots_.size(); ++probes) {
            const Slot& slot = slots_[index];
            if (!slot.occupied) return {false, probes};
            if (slot.key == key) return {true, probes};
            index = (index + step) % slots_.size();
        }
        return {false, slots_.size()};
    }

    std::size_t size() const { return size_; }

private:
    struct Slot {
        std::int64_t key = 0;
        bool occupied = false;
    };

    std::size_t primary(std::int64_t key) const {
        const auto value = static_cast<std::uint64_t>(key);
        return static_cast<std::size_t>(value % slots_.size());
    }

    std::size_t stride(std::int64_t key) const {
        if (strategy_ == Strategy::linear) return 1;
        // The benchmark and collision tests use prime capacities.
        return 1 + static_cast<std::size_t>(static_cast<std::uint64_t>(key) % (slots_.size() - 1));
    }

    std::vector<Slot> slots_;
    Strategy strategy_;
    std::size_t size_ = 0;
};

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error("self-test failed: " + message);
}

void run_self_tests() {
    for (const auto strategy : {ProbeTable::Strategy::linear, ProbeTable::Strategy::double_hash}) {
        ProbeTable table(7, strategy);
        require(table.insert(10).found, "first insert");
        require(table.insert(17).found, "second insert");
        const Result duplicate = table.insert(10);
        require(!duplicate.found && duplicate.probes <= 7, "duplicate detection");
        require(table.size() == 2, "duplicate does not increase size");
        require(table.find(17).found, "successful lookup");
        require(!table.find(24).found, "missing lookup");

        ProbeTable collision_table(7, strategy);
        for (std::int64_t i = 0; i < 7; ++i) {
            const Result inserted = collision_table.insert(i * 7);
            require(inserted.found, "insert keys with the same primary bucket");
        }
        require(collision_table.size() == 7, "collision table reaches full capacity");
        for (std::int64_t i = 0; i < 7; ++i) {
            require(collision_table.find(i * 7).found, "find collision key in full table");
        }
        const Result full_duplicate = collision_table.insert(0);
        require(!full_duplicate.found && full_duplicate.probes <= 7, "duplicate found in full table");
        const Result full_miss = collision_table.find(1000);
        require(!full_miss.found && full_miss.probes <= 7, "miss terminates in full table");
        require(!collision_table.insert(1000).found, "new key rejected by full table");
    }
}

struct Totals {
    std::uint64_t insert_probes = 0;
    std::uint64_t hit_probes = 0;
    std::uint64_t miss_probes = 0;
};

Totals measure(ProbeTable::Strategy strategy, const std::vector<std::int64_t>& keys,
               const std::vector<std::int64_t>& misses) {
    ProbeTable table(8191, strategy);
    Totals totals;
    for (const auto key : keys) {
        const Result result = table.insert(key);
        if (!result.found) throw std::runtime_error("unexpected duplicate or full table in workload");
        totals.insert_probes += result.probes;
    }
    for (const auto key : keys) {
        const Result result = table.find(key);
        if (!result.found) throw std::runtime_error("inserted key was not found");
        totals.hit_probes += result.probes;
    }
    for (const auto key : misses) {
        const Result result = table.find(key);
        if (result.found) throw std::runtime_error("miss set overlaps inserted keys");
        totals.miss_probes += result.probes;
    }
    return totals;
}

void print_row(const char* name, std::size_t count, const Totals& totals) {
    std::cout << std::left << std::setw(13) << name << std::right << std::fixed << std::setprecision(3)
              << static_cast<double>(totals.insert_probes) / count << "  "
              << static_cast<double>(totals.hit_probes) / count << "  "
              << static_cast<double>(totals.miss_probes) / count << '\n';
}

void run_benchmark() {
    constexpr std::size_t capacity = 8191;
    constexpr std::uint64_t seed = 20260417;
    constexpr std::size_t miss_count = 4096;
    std::mt19937_64 rng(seed);
    std::vector<std::int64_t> keys;
    keys.reserve(capacity);
    while (keys.size() < capacity) {
        const auto candidate = static_cast<std::int64_t>(rng());
        if (std::find(keys.begin(), keys.end(), candidate) == keys.end()) keys.push_back(candidate);
    }
    std::vector<std::int64_t> misses;
    misses.reserve(miss_count);
    while (misses.size() < miss_count) {
        const auto candidate = static_cast<std::int64_t>(rng());
        if (std::find(keys.begin(), keys.end(), candidate) == keys.end()) misses.push_back(candidate);
    }

    std::cout << "capacity=" << capacity << " seed=" << seed << " miss_queries=" << miss_count << '\n';
    std::cout << "load   strategy      insert   successful   unsuccessful\n";
    for (const double load : {0.50, 0.70, 0.85, 0.95}) {
        const std::size_t count = static_cast<std::size_t>(capacity * load);
        const std::vector<std::int64_t> workload(keys.begin(), keys.begin() + static_cast<std::ptrdiff_t>(count));
        const Totals linear = measure(ProbeTable::Strategy::linear, workload, misses);
        const Totals doubled = measure(ProbeTable::Strategy::double_hash, workload, misses);
        std::cout << std::fixed << std::setprecision(2) << load << "   ";
        print_row("linear", count, linear);
        std::cout << "       ";
        print_row("double_hash", count, doubled);
    }
}

}  // namespace

int main() {
    try {
        run_self_tests();
        std::cout << "self-tests: passed\n";
        run_benchmark();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
