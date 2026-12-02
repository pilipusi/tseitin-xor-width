#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_set>
#include <utility>
#include <vector>

using Row = std::uint64_t;
constexpr Row rhs = Row{1} << 63;
constexpr Row support = ~rhs;

bool refutes(std::vector<Row>& rows, std::size_t next, int width) {
    std::unordered_set<Row> seen(rows.begin(), rows.end());
    for (; next < rows.size(); ++next) {
        Row left = rows[next];
        for (std::size_t j = 0; j < next; ++j) {
            Row right = rows[j];
            if (!(left & right & support) || std::popcount((left | right) & support) > width + 1)
                continue;
            Row result = left ^ right;
            if (result == rhs) return true;
            if (result && seen.insert(result).second) rows.push_back(result);
        }
    }
    return false;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int id, n, m;
    while (std::cin >> id >> n >> m) {
        if (n < 6 || m >= 63 || 2 * m != 3 * n) throw std::runtime_error("invalid graph size");
        std::vector<std::pair<int, int>> edges(m);
        std::vector<Row> neighbor(n);
        std::vector<Row> stars(n);
        for (int i = 0; i < m; ++i) {
            auto& [a, b] = edges[i];
            if (!(std::cin >> a >> b) || a < 0 || b < 0 || a >= n || b >= n || a == b
                    || (neighbor[a] & (Row{1} << b))) throw std::runtime_error("invalid edge");
            neighbor[a] |= Row{1} << b;
            neighbor[b] |= Row{1} << a;
            stars[a] |= Row{1} << i;
            stars[b] |= Row{1} << i;
        }
        for (int a = 0; a < n; ++a) {
            if (std::popcount(neighbor[a]) != 3) throw std::runtime_error("not cubic");
            for (Row next = neighbor[a]; next; next &= next - 1)
                if (neighbor[a] & neighbor[std::countr_zero(next)]) throw std::runtime_error("not triangle-free");
        }
        Row visited = 1;
        for (Row frontier = 1; frontier;) {
            Row adjacent = 0;
            for (Row set = frontier; set; set &= set - 1) adjacent |= neighbor[std::countr_zero(set)];
            frontier = adjacent & ~visited;
            visited |= frontier;
        }
        if (std::popcount(visited) != n) throw std::runtime_error("not connected");
        stars.front() |= rhs;
        auto baseline = stars;
        if (refutes(baseline, 0, 4)) throw std::logic_error("triangle-free baseline refuted at width four");
        const bool width_five = refutes(stars, 0, 5);
        int trials = 0;
        std::vector<std::pair<int, int>> winners;
        for (int i = 0; i < m; ++i) {
            const auto [a, b] = edges[i];
            for (int j = i + 1; j < m; ++j) {
                const auto [c, d] = edges[j];
                if (a == c || a == d || b == c || b == d) continue;
                if (!((neighbor[a] | neighbor[b]) & ((Row{1} << c) | (Row{1} << d)))) continue;
                auto trial = baseline;
                trial.push_back((Row{1} << i) | (Row{1} << j) | (Row{1} << m));
                ++trials;
                if (refutes(trial, baseline.size(), 4)) winners.emplace_back(i, j);
            }
        }
        std::cout << id << ' ' << static_cast<int>(width_five) << ' ' << trials;
        for (auto [i, j] : winners) std::cout << ' ' << i << ' ' << j;
        std::cout << '\n';
    }
}
