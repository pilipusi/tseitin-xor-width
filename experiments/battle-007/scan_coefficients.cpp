#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

struct Equation {
    std::uint32_t support;
    std::uint32_t coefficients;
};

constexpr int n = 18;
constexpr int m = 27;
constexpr std::uint32_t bit(int i) { return std::uint32_t{1} << i; }

class Saturation {
    std::vector<std::uint32_t> seen = std::vector<std::uint32_t>(bit(n + 1));
    std::uint32_t epoch = 0;

public:
    bool refutes(std::vector<Equation>& rows, std::size_t next, int width) {
        if (++epoch == 0) {
            std::fill(seen.begin(), seen.end(), 0);
            ++epoch;
        }
        for (const auto row : rows) seen[row.coefficients] = epoch;
        for (; next < rows.size(); ++next) {
            const auto a = rows[next];
            for (std::size_t i = 0; i < next; ++i) {
                const auto b = rows[i];
                const auto coefficients = a.coefficients ^ b.coefficients;
                if (seen[coefficients] == epoch || !(a.support & b.support) ||
                    std::popcount(a.support | b.support) > width + 1)
                    continue;
                const auto support = a.support ^ b.support;
                if (coefficients == bit(n) - 1) {
                    if (support != 0) throw std::logic_error("vertex coefficients do not cancel");
                    return true;
                }
                seen[coefficients] = epoch;
                rows.push_back({support, coefficients});
            }
        }
        return false;
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    Saturation solver;
    int id, order, edges;
    while (std::cin >> id >> order >> edges) {
        if (order != n || edges != m) throw std::runtime_error("not order 18 and size 27");
        std::vector<Equation> stars(n);
        for (int v = 0; v < n; ++v) stars[v] = {0, bit(v)};
        for (int e = 0; e < m; ++e) {
            int a, b;
            if (!(std::cin >> a >> b) || a < 0 || a >= b || b >= n)
                throw std::runtime_error("invalid edge");
            stars[a].support |= bit(e);
            stars[b].support |= bit(e);
        }
        if (std::any_of(stars.begin(), stars.end(), [](Equation row) {
            return std::popcount(row.support) != 3;
        })) throw std::runtime_error("not cubic");
        auto closure_four = stars;
        if (solver.refutes(closure_four, 0, 4)) throw std::runtime_error("baseline width four");
        const bool width_five = solver.refutes(stars, 0, 5);
        std::cout << id << ' ' << width_five << ' ' << m * (m - 1) / 2;
        std::vector<Equation> extended;
        extended.reserve(256);
        for (int i = 0; i < m; ++i) for (int j = i + 1; j < m; ++j) {
            extended.assign(closure_four.begin(), closure_four.end());
            extended.push_back({bit(m) | bit(i) | bit(j), bit(n)});
            if (solver.refutes(extended, closure_four.size(), 4)) std::cout << ' ' << i << ' ' << j;
        }
        std::cout << '\n';
    }
}
