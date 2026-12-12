"""Entry for make.fun competition u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.

Single-source shortest paths on a large sparse directed graph with
non-negative integer weights. Input: N M Q, then M edges u v w, then
Q queries s t. Output per query: exact minimum total weight, or -1.
Queries sharing a source share one Dijkstra run, which stops once
every target for that source is settled.

Design notes: reading all integers at once beats line-by-line
parsing on large inputs. Adjacency as a list of lists keeps the
sparse graph compact. Grouping queries by source turns repeated
questions into one search each. Stopping when the last wanted
target settles avoids exploring the rest of the graph. A stamp
array marks distances from the current run, so clearing state
between sources costs nothing. Unreachable targets stay minus
one, and a target equal to its source settles at zero.
"""
import sys
from heapq import heappush, heappop


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m, q = data[0], data[1], data[2]
    adj = [[] for _ in range(n + 1)]
    i = 3
    for _ in range(m):
        u, v, w = data[i], data[i + 1], data[i + 2]
        i += 3
        if 0 <= u <= n and 0 <= v <= n:
            adj[u].append((v, w))
    queries = []
    by_source = {}
    for idx in range(q):
        s, t = data[i], data[i + 1]
        i += 2
        queries.append((s, t))
        by_source.setdefault(s, []).append(t)
    answers = {}
    INF = 1 << 62
    dist = [INF] * (n + 1)
    stamp = [0] * (n + 1)
    run = 0
    for s, targets in by_source.items():
        run += 1
        want = set(targets)
        settled = {}
        if not (0 <= s <= n):
            for t in targets:
                answers[(s, t)] = -1
            continue
        dist[s] = 0
        stamp[s] = run
        heap = [(0, s)]
        while heap and len(settled) < len(want):
            d, u = heappop(heap)
            if stamp[u] != run or d != dist[u]:
                continue
            if u in want:
                settled[u] = d
                if len(settled) == len(want):
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != run or nd < dist[v]:
                    stamp[v] = run
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t in targets:
            answers[(s, t)] = settled.get(t, -1)
    out = "\n".join(str(answers[(s, t)]) for s, t in queries)
    sys.stdout.write(out + ("\n" if out else ""))


if __name__ == "__main__":
    solve()
