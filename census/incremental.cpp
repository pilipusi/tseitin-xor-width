#define main hunt5_main
#include "search.cpp"
#undef main

#include <atomic>
#include <stdexcept>
#include <thread>

constexpr U rhs_bit = U(1) << 63;
constexpr unsigned hash_size = 4096;

struct IncrementalClosure {
    struct Equation {
        U row;
        unsigned slot;
    };
    std::vector<Equation> rows;
    std::array<U, hash_size> table{};
    int edge_count;

    explicit IncrementalClosure(const Solver& solver) : edge_count(solver.m) {
        rows.reserve(512);
        for (int i = 0; i < solver.n; ++i)
            insert(solver.stars[i] | (i == 0 ? rhs_bit : 0));
        if (saturate(0)) throw std::logic_error("width-four baseline contradiction");
    }

    bool insert(U row) {
        const U support = row & ~rhs_bit;
        if (!support) return row != 0;
        unsigned slot = (support * UINT64_C(0x9e3779b97f4a7c15)) >> 52;
        while (table[slot]) {
            const U difference = row ^ table[slot];
            if (!(difference & ~rhs_bit)) return difference != 0;
            slot = (slot + 1) & (hash_size - 1);
        }
        if (rows.size() >= hash_size / 2) throw std::logic_error("closure exceeded table capacity");
        table[slot] = row;
        rows.push_back({row, slot});
        return false;
    }

    bool saturate(unsigned start) {
        for (unsigned i = start; i < rows.size(); ++i) {
            const U a = rows[i].row;
            for (unsigned j = 0; j < i; ++j) {
                const U b = rows[j].row;
                if ((a & b & ~rhs_bit) && __builtin_popcountll((a | b) & ~rhs_bit) <= 5
                        && insert(a ^ b)) return true;
            }
        }
        return false;
    }

    bool extend(U pair, int index) {
        const unsigned start = rows.size();
        return insert(pair | (U(1) << (edge_count + index))) || saturate(start);
    }

    void restore(unsigned size) {
        while (rows.size() > size) {
            table[rows.back().slot] = 0;
            rows.pop_back();
        }
    }
};

struct Job {
    std::vector<int> pairs;
    U used;
};

void make_jobs(const Solver& solver, std::vector<Job>& jobs, std::vector<int>& pairs, U used) {
    if (pairs.size() == 2) {
        jobs.push_back({pairs, used});
        return;
    }
    const int lower = pairs.empty() ? -1 : pairs.back();
    for (auto i = std::upper_bound(solver.pairIds.begin(), solver.pairIds.end(), lower);
         i != solver.pairIds.end(); ++i) {
        const int p = *i;
        if ((solver.pairMask[p] & used)
                || (pairs.empty() ? solver.pairMin[p] != p : solver.pairMin[p] < pairs.front())) continue;
        pairs.push_back(p);
        if (solver.canonical(pairs)) make_jobs(solver, jobs, pairs, used | solver.pairMask[p]);
        pairs.pop_back();
    }
}

struct Worker {
    const Solver& solver;
    const int target;
    IncrementalClosure closure;
    std::array<uint64_t, 7> visited{};
    std::array<uint64_t, 7> contradictions{};
    std::vector<int> witness;

    void visit(std::vector<int>& pairs, U used) {
        const unsigned size = pairs.size();
        ++visited[size];
        if (size == static_cast<unsigned>(target)) return;
        for (auto i = std::upper_bound(solver.pairIds.begin(), solver.pairIds.end(), pairs.back());
             i != solver.pairIds.end(); ++i) {
            const int p = *i;
            const U mask = solver.pairMask[p];
            if ((mask & used) || solver.pairMin[p] < pairs.front()) continue;
            pairs.push_back(p);
            if (solver.canonical(pairs)) {
                const unsigned restore = closure.rows.size();
                const bool refuted = closure.extend(mask, size);
                if (refuted) {
                    ++contradictions[size + 1];
                    if (witness.empty()) witness = pairs;
                } else {
                    visit(pairs, used | mask);
                }
                closure.restore(restore);
            }
            pairs.pop_back();
        }
    }
};

#ifndef HUNT6_NO_MAIN
int main(int argc, char** argv) {
    if (argc != 4) return 2;
    const int budget = std::stoi(argv[1]);
    const int workers = std::stoi(argv[2]);
    const bool nonincident_only = std::stoi(argv[3]);
    if (budget < 2 || budget > 6 || workers < 1) return 2;
    const Solver solver(nonincident_only, false, 4);
    if (solver.n != 20 || solver.m != 30) throw std::invalid_argument("expected the dodecahedral graph");
    std::vector<int> empty;
    std::vector<Job> jobs;
    make_jobs(solver, jobs, empty, 0);
    std::atomic<unsigned> cursor{0};
    std::atomic<unsigned> finished{0};
    std::vector<Worker> accumulators;
    for (int i = 0; i < workers; ++i)
        accumulators.push_back(Worker{solver, budget, IncrementalClosure(solver), {}, {}, {}});
    std::cerr << jobs.size() << " job prefixes" << std::endl;
    std::vector<std::thread> pool;
    for (auto& worker : accumulators) {
        pool.emplace_back([&cursor, &finished, &jobs, worker_pointer = &worker, &solver] {
            auto& worker = *worker_pointer;
            const unsigned base = worker.closure.rows.size();
            const unsigned progress_interval = jobs.size() / 20 + 1;
            while (true) {
                const auto index = cursor.fetch_add(1);
                if (index >= jobs.size()) break;
                auto job = jobs[index];
                for (unsigned j = 0; j < job.pairs.size(); ++j)
                    if (worker.closure.extend(solver.pairMask[job.pairs[j]], j))
                        throw std::logic_error("contradiction at known-negative prefix");
                worker.visit(job.pairs, job.used);
                worker.closure.restore(base);
                const unsigned done = finished.fetch_add(1) + 1;
                if (done % progress_interval == 0)
                    std::cerr << "prefixes finished " << done << std::endl;
            }
        });
    }
    for (auto& task : pool) task.join();
    for (const auto& worker : accumulators)
        if (!worker.witness.empty()) solver.show(worker.witness, 0);
    for (int k = 2; k <= budget; ++k) {
        uint64_t count = 0, refutations = 0;
        for (const auto& worker : accumulators) {
            count += worker.visited[k] + worker.contradictions[k];
            refutations += worker.contradictions[k];
        }
        std::cout << k << ' ' << count << ' ' << refutations << '\n';
    }
}
#endif
