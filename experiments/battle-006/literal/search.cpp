#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

using Mask = std::uint32_t;
using Index = std::uint32_t;
constexpr Index no_parent = std::numeric_limits<Index>::max();

struct Clause {
    Mask positive;
    Mask negative;
    std::uint64_t key() const {
        return (std::uint64_t{positive} << 32) | negative;
    }
};

struct Line {
    Clause clause;
    Index positive_parent = no_parent;
    Index negative_parent = no_parent;
    int pivot = -1;
};

class FixedPoint {
    std::vector<Line> lines;
    std::unordered_set<std::uint64_t> known;
    std::array<std::vector<Index>, 32> positive;
    std::array<std::vector<Index>, 32> negative;

    bool add(Clause clause, Index left = no_parent, Index right = no_parent, int pivot = -1) {
        if (!known.insert(clause.key()).second) return false;
        const auto id = static_cast<Index>(lines.size());
        lines.push_back({clause, left, right, pivot});
        for (Mask p = clause.positive; p; p &= p - 1)
            positive[std::countr_zero(p)].push_back(id);
        for (Mask n = clause.negative; n; n &= n - 1)
            negative[std::countr_zero(n)].push_back(id);
        return (clause.positive | clause.negative) == 0;
    }

    bool resolve(Index left, Index right, unsigned pivot) {
        const auto a = lines[left].clause, b = lines[right].clause;
        const Mask bit = Mask{1} << pivot;
        const Clause result{(a.positive & ~bit) | b.positive,
                            a.negative | (b.negative & ~bit)};
        // A nontautological resolvent with a tautological parent is subsumed
        // by the other parent, so tautologies add no width-refutation power.
        return !(result.positive & result.negative)
            && std::popcount(result.positive | result.negative) <= 4
            && add(result, left, right, pivot);
    }

public:
    void seed(const std::array<int, 3>& row, bool rhs) {
        for (unsigned assignment = 0; assignment < 8; ++assignment) {
            if (std::popcount(assignment) % 2 == rhs) continue;
            Clause clause{};
            for (unsigned i = 0; i < row.size(); ++i) {
                const Mask bit = Mask{1} << row[i];
                if ((assignment >> i) & 1) clause.negative |= bit;
                else clause.positive |= bit;
            }
            add(clause);
        }
    }

    std::size_t size() const { return lines.size(); }

    bool contradicts(std::size_t first_new = 0) {
        for (Index i = first_new; i < lines.size(); ++i) {
            const Clause clause = lines[i].clause;
            for (Mask p = clause.positive; p; p &= p - 1) {
                const unsigned pivot = std::countr_zero(p);
                const auto& candidates = negative[pivot];
                for (std::size_t k = 0; k < candidates.size() && candidates[k] < i; ++k)
                    if (resolve(i, candidates[k], pivot)) return true;
            }
            for (Mask n = clause.negative; n; n &= n - 1) {
                const unsigned pivot = std::countr_zero(n);
                const auto& candidates = positive[pivot];
                for (std::size_t k = 0; k < candidates.size() && candidates[k] < i; ++k)
                    if (resolve(candidates[k], i, pivot)) return true;
            }
        }
        return false;
    }

    void write_proof(const std::string& path) const {
        std::vector<bool> needed(lines.size());
        needed.back() = true;
        for (std::size_t i = lines.size(); i-- > 0;) {
            if (!needed[i] || lines[i].positive_parent == no_parent) continue;
            needed[lines[i].positive_parent] = needed[lines[i].negative_parent] = true;
        }
        std::ofstream out(path);
        if (!out) throw std::runtime_error("could not open proof output");
        std::vector<Index> renumber(lines.size());
        Index next = 0;
        for (std::size_t i = 0; i < lines.size(); ++i) {
            if (!needed[i]) continue;
            const auto& step = lines[i];
            renumber[i] = next++;
            out << renumber[i];
            if (step.positive_parent == no_parent) out << " -1 -1 -1";
            else out << ' ' << renumber[step.positive_parent] << ' '
                     << renumber[step.negative_parent] << ' ' << step.pivot;
            out << ' ' << step.clause.positive << ' ' << step.clause.negative << '\n';
        }
    }
};

int main(int argc, char** argv) {
    try {
        std::cout << "graph_id,n,e1,e2,win\n";
        int id, n, m;
        bool emitted = false;
        while (std::cin >> id >> n >> m) {
            if (n < 4 || m != 3 * n / 2 || m >= 32)
                throw std::runtime_error("invalid graph size");
            std::vector<std::vector<int>> incident(n);
            for (int i = 0; i < m; ++i) {
                int a, b;
                if (!(std::cin >> a >> b) || a < 0 || b < 0 || a >= n || b >= n || a == b)
                    throw std::runtime_error("invalid edge");
                incident[a].push_back(i);
                incident[b].push_back(i);
            }
            FixedPoint base;
            for (int v = 0; v < n; ++v) {
                if (incident[v].size() != 3) throw std::runtime_error("graph is not cubic");
                base.seed({incident[v][0], incident[v][1], incident[v][2]}, v == 0);
            }
            if (base.contradicts())
                throw std::runtime_error("a width-five graph refuted at width four");
            for (int a = 0; a < m; ++a) {
                for (int b = a + 1; b < m; ++b) {
                    auto extended = base;
                    extended.seed({a, b, m}, false);
                    // A pair of old lines has already been checked in base.
                    const bool win = extended.contradicts(base.size());
                    std::cout << id << ',' << n << ',' << a << ',' << b << ',' << win << '\n';
                    if (win && argc == 2 && !emitted) {
                        extended.write_proof(argv[1]);
                        std::cerr << "First witness " << id << ' ' << a << ' ' << b << '\n';
                        emitted = true;
                    }
                }
            }
            std::cout << std::flush;
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
