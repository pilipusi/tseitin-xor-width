#define HUNT6_NO_MAIN
#include "incremental.cpp"

#include <set>
#include <unordered_set>

using Bands = std::array<U, 3>;

U encode(const std::vector<int>& pairs) {
    U key = 0;
    for (int pair : pairs) key = (key << 10) | pair;
    return key;
}

std::vector<int> decode(U key) {
    std::vector<int> pairs;
    for (; key; key >>= 10) pairs.push_back(key & 1023);
    std::reverse(pairs.begin(), pairs.end());
    return pairs;
}

std::set<Bands> crossing_bands(const Solver& solver, int threshold, int budget) {
    struct Cut {
        U vertices;
        U edges;
    };
    std::vector<U> all(1U << solver.n);
    std::vector<Cut> small;
    for (unsigned i = 1; i < all.size(); ++i) {
        all[i] = all[i & (i - 1)] ^ solver.stars[__builtin_ctz(i)];
        if (__builtin_popcount(i) < threshold && __builtin_popcountll(all[i]) <= 8)
            small.push_back({i, all[i]});
    }
    std::set<Bands> bands;
    for (unsigned i = 0; i < small.size(); ++i) {
        const auto [s, a] = small[i];
        for (unsigned j = 0; j < i; ++j) {
            const auto [t, b] = small[j];
            if (__builtin_popcountll(s ^ t) < threshold || __builtin_popcountll(a ^ b) > 8) continue;
            Bands groups{a & ~b, b & ~a, a & b};
            const int saving = __builtin_popcountll(a | b) - 5;
            int available = 0;
            for (U group : groups) available += __builtin_popcountll(group) / 2;
            if (saving > available || saving > budget) continue;
            std::sort(groups.begin(), groups.end());
            bands.insert(groups);
        }
    }
    std::cout << "candidate_parent_cuts " << small.size() << '\n'
              << "band_patterns " << bands.size() << std::endl;
    return bands;
}

std::vector<std::vector<int>> canonical_triggers(const Solver& solver, const std::set<Bands>& bands) {
    std::unordered_set<U> labeled;
    for (const Bands& groups : bands) {
        const int saving = std::max(0, __builtin_popcountll(groups[0] | groups[1] | groups[2]) - 5);
        std::vector<int> candidates;
        for (int p : solver.pairIds) {
            const U mask = solver.pairMask[p];
            if (std::any_of(groups.begin(), groups.end(), [mask](U g) { return (mask & g) == mask; }))
                candidates.push_back(p);
        }
        auto choose = [&](auto&& visit, int need, unsigned first, U used, U key) -> void {
            if (!need) {
                labeled.insert(key);
                return;
            }
            for (unsigned i = first; i + need <= candidates.size(); ++i) {
                const int p = candidates[i];
                const U mask = solver.pairMask[p];
                if (!(mask & used)) visit(visit, need - 1, i + 1, used | mask, (key << 10) | p);
            }
        };
        choose(choose, saving, 0, 0, 0);
    }
    std::vector<std::vector<int>> result;
    std::array<uint64_t, 6> counts{};
    for (U key : labeled) {
        auto pairs = decode(key);
        if (!pairs.empty()) {
            if (std::any_of(pairs.begin(), pairs.end(), [&](int p) { return solver.pairMin[p] < pairs.front(); }))
                continue;
            if (!solver.canonical(pairs)) continue;
        }
        ++counts[pairs.size()];
        result.push_back(std::move(pairs));
    }
    std::sort(result.begin(), result.end(), [](const auto& a, const auto& b) { return encode(a) < encode(b); });
    std::cout << "labeled_triggers " << labeled.size() << '\n';
    for (unsigned i = 0; i < counts.size(); ++i)
        if (counts[i]) std::cout << "trigger_size " << i << " representatives " << counts[i] << '\n';
    return result;
}

struct CompletionWorker {
    const Solver& solver;
    const unsigned budget;
    IncrementalClosure closure;
    uint64_t exact = 0;
    uint64_t positive = 0;
    std::vector<int> witness;

    void enumerate(unsigned first, U used, std::vector<int>& pairs) {
        const unsigned size = pairs.size();
        if (size == budget) {
            ++exact;
            return;
        }
        for (unsigned i = first; i < solver.pairIds.size(); ++i) {
            const int pair = solver.pairIds[i];
            const U mask = solver.pairMask[pair];
            if (mask & used) continue;
            const unsigned start = closure.rows.size();
            pairs.push_back(pair);
            if (closure.extend(mask, size)) {
                ++positive;
                if (witness.empty()) witness = pairs;
                if (size + 1 == budget) ++exact;
            } else {
                enumerate(i + 1, used | mask, pairs);
            }
            closure.restore(start);
            pairs.pop_back();
        }
    }

    void run(std::vector<int> trigger) {
        const unsigned start = closure.rows.size();
        U used = 0;
        for (unsigned j = 0; j < trigger.size(); ++j) {
            const U mask = solver.pairMask[trigger[j]];
            used |= mask;
            if (closure.extend(mask, j)) {
                ++positive;
                if (witness.empty()) witness.assign(trigger.begin(), trigger.begin() + j + 1);
                closure.restore(start);
                return;
            }
        }
        enumerate(0, used, trigger);
        closure.restore(start);
    }
};

int main(int argc, char** argv) {
    if (argc != 2 && argc != 5) return 2;
    const int workers = std::stoi(argv[1]);
    const int threshold = argc == 5 ? std::stoi(argv[2]) : 10;
    const int budget = argc == 5 ? std::stoi(argv[3]) : 6;
    const bool nonincident_only = argc == 5 && std::string(argv[4]) == "nonincident";
    if (workers < 1 || threshold < 2 || budget < 1 || budget > 8
            || (argc == 5 && !nonincident_only)) return 2;
    const auto started = std::chrono::steady_clock::now();
    const Solver solver(nonincident_only, false, 4);
    if (solver.n > 20 || solver.n < threshold || solver.m >= 32 || 2 * budget > solver.m)
        throw std::invalid_argument("invalid graph size or vertex threshold");
    const auto triggers = canonical_triggers(solver, crossing_bands(solver, threshold, budget));
    if (triggers.empty()) throw std::logic_error("empty trigger collection");
    std::atomic<unsigned> cursor{0};
    std::vector<CompletionWorker> accumulators;
    for (int i = 0; i < workers; ++i)
        accumulators.push_back({solver, static_cast<unsigned>(budget), IncrementalClosure(solver), 0, 0, {}});
    std::vector<std::thread> threads;
    for (auto& worker : accumulators) {
        threads.emplace_back([&cursor, &triggers, worker_pointer = &worker] {
            auto& worker = *worker_pointer;
            while (true) {
                const auto i = cursor.fetch_add(1);
                if (i >= triggers.size()) return;
                worker.run(triggers[i]);
            }
        });
    }
    for (auto& thread : threads) thread.join();
    uint64_t exact = 0, positive = 0;
    for (const auto& worker : accumulators) {
        exact += worker.exact;
        positive += worker.positive;
        if (!worker.witness.empty()) solver.show(worker.witness, 0);
    }
    std::cout << "completion_tests " << exact << '\n'
              << "refuting_closures " << positive << '\n'
              << "seconds " << std::chrono::duration<double>(std::chrono::steady_clock::now() - started).count()
              << std::endl;
}
