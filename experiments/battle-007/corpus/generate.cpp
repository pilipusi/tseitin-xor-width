#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Hash = std::uint64_t;
using Edge = std::pair<int, int>;
constexpr int n = 18;
constexpr Mask all = (Mask(1) << n) - 1;
constexpr Mask bit(int v) { return Mask(1) << v; }

struct Signature {
    std::array<Hash, n> colors;
    std::array<std::array<unsigned char, n>, n> distance;
    std::array<std::array<Mask, n>, n> at_distance;
};

Hash mix(Hash h, Hash v) {
    v ^= v >> 30;
    v *= UINT64_C(0xbf58476d1ce4e5b9);
    v ^= v >> 27;
    v *= UINT64_C(0x94d049bb133111eb);
    return (h * UINT64_C(0x9e3779b185ebca87)) ^ (v ^ (v >> 31));
}

Signature describe(const std::array<Mask, n>& adj) {
    Signature signature{};
    for (int src = 0; src < n; ++src) {
        Mask layer = bit(src);
        Mask seen = 0;
        int depth = 0;
        Hash color = 1;
        while (layer) {
            signature.at_distance[src][depth] = layer;
            color = mix(color, std::popcount(layer));
            seen |= layer;
            Mask next = 0;
            for (Mask active = layer; active; active &= active - 1) {
                const int v = std::countr_zero(active);
                signature.distance[src][v] = depth;
                next |= adj[v];
            }
            layer = next & ~seen;
            ++depth;
        }
        if (seen != all) throw std::runtime_error("Generated a disconnected graph");
        signature.colors[src] = color;
    }
    for (int round = 0; round < 2; ++round) {
        const auto old = signature.colors;
        for (int v = 0; v < n; ++v) {
            std::array<Hash, 3> neighbors{};
            int count = 0;
            for (Mask active = adj[v]; active; active &= active - 1)
                neighbors.at(count++) = old[std::countr_zero(active)];
            if (count != 3) throw std::runtime_error("Generated a noncubic graph");
            std::sort(neighbors.begin(), neighbors.end());
            Hash color = old[v];
            for (Hash neighbor : neighbors) color = mix(color, neighbor);
            signature.colors[v] = color;
        }
    }
    return signature;
}

bool extend(const Signature& a, const Signature& b, const std::array<Mask, n>& options, Mask pending) {
    if (!pending) return true;
    int selected = -1;
    int minimum = n + 1;
    for (Mask remaining = pending; remaining; remaining &= remaining - 1) {
        const int u = std::countr_zero(remaining);
        const int count = std::popcount(options[u]);
        if (!count) return false;
        if (count < minimum) {
            selected = u;
            minimum = count;
        }
    }
    pending ^= bit(selected);
    for (Mask choices = options[selected]; choices; choices &= choices - 1) {
        const int mapped = std::countr_zero(choices);
        std::array<Mask, n> updated;
        for (Mask remaining = pending; remaining; remaining &= remaining - 1) {
            const int u = std::countr_zero(remaining);
            updated[u] = options[u] & b.at_distance[mapped][a.distance[selected][u]];
        }
        if (extend(a, b, updated, pending)) return true;
    }
    return false;
}

bool isomorphic(const Signature& a, const Signature& b) {
    std::array<Mask, n> options{};
    for (int u = 0; u < n; ++u)
        for (int v = 0; v < n; ++v)
            if (a.colors[u] == b.colors[v]) options[u] |= bit(v);
    return extend(a, b, options, all);
}

struct Registry {
    std::unordered_map<Hash, std::vector<Signature>> buckets;
    std::vector<std::vector<Edge>> graphs;

    void insert(std::vector<Edge> edges) {
        std::array<Mask, n> adj{};
        for (const auto& [u, v] : edges) {
            if (u == v || (adj[u] & bit(v))) throw std::runtime_error("Generated a nonsimple graph");
            adj[u] |= bit(v);
            adj[v] |= bit(u);
        }
        for (const auto& [u, v] : edges)
            if (adj[u] & adj[v]) throw std::runtime_error("Generated a triangle");
        auto signature = describe(adj);
        auto sorted = signature.colors;
        std::sort(sorted.begin(), sorted.end());
        Hash key = 3;
        for (const Hash color : sorted) key = mix(key, color);
        auto& peers = buckets[key];
        for (const auto& peer : peers)
            if (isomorphic(signature, peer)) return;
        peers.push_back(std::move(signature));
        std::sort(edges.begin(), edges.end());
        graphs.push_back(std::move(edges));
    }
};

int main() {
    constexpr int previous = n - 2;
    constexpr int m = 3 * previous / 2;
    Registry registry;
    int source_count;
    if (!(std::cin >> source_count)) return 2;
    std::size_t expansions = 0;
    for (int g = 0; g < source_count; ++g) {
        std::array<Edge, m> source{};
        std::array<std::array<int, previous>, previous> ids;
        for (auto& row : ids) row.fill(-1);
        for (int i = 0; i < m; ++i) {
            auto& [a, b] = source[i];
            if (!(std::cin >> a >> b) || a < 0 || b < 0 || a >= b || b >= previous || ids[a][b] >= 0)
                throw std::runtime_error("Unexpected source edge");
            ids[a][b] = ids[b][a] = i;
        }
        std::vector<Mask> triangles;
        for (int a = 0; a < previous; ++a)
            for (int b = a + 1; b < previous; ++b) if (ids[a][b] >= 0)
                for (int c = b + 1; c < previous; ++c) if (ids[a][c] >= 0 && ids[b][c] >= 0)
                    triangles.push_back(bit(ids[a][b]) | bit(ids[a][c]) | bit(ids[b][c]));

        for (int i = 0; i < m; ++i) for (int j = i + 1; j < m; ++j) {
            const auto [a, b] = source[i];
            const auto [c, d] = source[j];
            if (a == c || a == d || b == c || b == d) continue;
            const Mask split = bit(i) | bit(j);
            if (std::any_of(triangles.begin(), triangles.end(), [=](Mask triangle) {
                return !(split & triangle);
            })) continue;
            std::vector<Edge> candidate{{a, previous}, {b, previous}, {c, previous + 1},
                                        {d, previous + 1}, {previous, previous + 1}};
            for (int k = 0; k < m; ++k) if (k != i && k != j) candidate.push_back(source[k]);
            registry.insert(std::move(candidate));
            ++expansions;
        }
    }

    std::cerr << source_count << " base graphs, " << expansions << " triangle-free expansions, "
              << registry.graphs.size() << " isomorphism classes\n";
    std::sort(registry.graphs.begin(), registry.graphs.end());
    std::cout << '[';
    const char* separator = "";
    for (const auto& graph : registry.graphs) {
        std::cout << separator << "{\"n\":" << n << ",\"edges\":[";
        separator = ",";
        const char* edge_separator = "";
        for (const auto& [u, v] : graph) {
            std::cout << edge_separator << '[' << u << ',' << v << ']';
            edge_separator = ",";
        }
        std::cout << "]}";
    }
    std::cout << "]\n";
}
