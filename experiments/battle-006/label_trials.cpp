#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;

struct Row {
    Mask support;
    Mask coefficients;
};

class ParityClosure {
public:
    explicit ParityClosure(int vertex_count)
        : all_vertices_((Mask{1} << vertex_count) - 1),
          seen_(Mask{1} << (vertex_count + 1), 0) {}

    bool close(std::vector<Row>& rows, std::size_t first, int width) {
        if (++epoch_ == 0) {
            std::fill(seen_.begin(), seen_.end(), 0);
            ++epoch_;
        }
        for (const auto& row : rows) {
            seen_[row.coefficients] = epoch_;
        }
        for (std::size_t i = first; i < rows.size(); ++i) {
            const Row left = rows[i];
            for (std::size_t j = 0; j < i; ++j) {
                const Row right = rows[j];
                const Mask coefficients = left.coefficients ^ right.coefficients;
                if (seen_[coefficients] == epoch_ || !(left.support & right.support)
                    || std::popcount(left.support | right.support) > width + 1) {
                    continue;
                }
                const Mask support = left.support ^ right.support;
                if (coefficients == all_vertices_) {
                    if (support != 0) {
                        throw std::logic_error("all vertex equations must cancel their supports");
                    }
                    return true;
                }
                seen_[coefficients] = epoch_;
                rows.push_back({support, coefficients});
            }
        }
        return false;
    }

private:
    Mask all_vertices_;
    std::vector<std::uint32_t> seen_;
    std::uint32_t epoch_ = 0;
};

void run_graph(int graph_id, int n, int m) {
    if (n < 4 || n > 16 || m * 2 != n * 3) {
        throw std::runtime_error("graph is not in the supported cubic order range");
    }
    std::vector<Row> stars(n);
    std::vector<Mask> neighbors(n, 0);
    for (int vertex = 0; vertex < n; ++vertex) {
        stars[vertex] = {0, Mask{1} << vertex};
    }
    for (int edge = 0; edge < m; ++edge) {
        int a, b;
        if (!(std::cin >> a >> b) || a < 0 || a >= n || b < 0 || b >= n || a == b
            || (neighbors[a] & (Mask{1} << b))) {
            throw std::runtime_error("invalid graph edge at graph " + std::to_string(graph_id));
        }
        stars[a].support |= Mask{1} << edge;
        stars[b].support |= Mask{1} << edge;
        neighbors[a] |= Mask{1} << b;
        neighbors[b] |= Mask{1} << a;
    }
    if (std::any_of(stars.begin(), stars.end(),
                    [](const Row& row) { return std::popcount(row.support) != 3; })) {
        throw std::runtime_error("noncubic graph");
    }
    Mask connected = 1;
    for (Mask old = 0; old != connected;) {
        old = connected;
        for (int vertex = 0; vertex < n; ++vertex) {
            if (old & (Mask{1} << vertex)) {
                connected |= neighbors[vertex];
            }
        }
    }
    if (std::popcount(connected) != n) {
        throw std::runtime_error("disconnected graph");
    }

    ParityClosure solver(n);
    auto baseline = stars;
    if (solver.close(baseline, 0, 4) || !solver.close(stars, 0, 5)) {
        throw std::runtime_error("baseline does not have width 5 at graph "
                                 + std::to_string(graph_id));
    }

    std::vector<Row> trial;
    trial.reserve(128);
    const Mask z = Mask{1} << m;
    for (int e1 = 0; e1 < m; ++e1) {
        for (int e2 = e1 + 1; e2 < m; ++e2) {
            trial.assign(baseline.begin(), baseline.end());
            trial.push_back({z | (Mask{1} << e1) | (Mask{1} << e2), Mask{1} << n});
            // The old-old joins were exhausted before this extension was added.
            const bool win = solver.close(trial, baseline.size(), 4);
            std::cout << graph_id << ',' << n << ',' << e1 << ',' << e2 << ',' << win << '\n';
        }
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout << "graph_id,n,e1,e2,win\n";
    try {
        int graph_id, n, m;
        while (std::cin >> graph_id >> n >> m) {
            run_graph(graph_id, n, m);
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
