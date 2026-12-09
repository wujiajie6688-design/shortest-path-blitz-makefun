#!/usr/bin/env python3
"""Shortest Path Blitz - fastest single-source shortest path solver.

Input (one case):
    N M Q
    M lines: u v w   (directed edge u -> v, weight w >= 0)
    Q lines: s t     (query: shortest distance s -> t, or -1)

Output: one exact integer per query, one per line.

Modes (the bounty rules say entries read a file and write a file, while
the brief describes stdin/stdout, so support all of them):
  - `python3 main.py <infile> <outfile>`
  - if /input/*.in exists and no argv: process every case there,
    writing /output/<same id>.out
  - otherwise: read stdin, write stdout

Speed: queries are grouped by source; one Dijkstra run per distinct
source, stopping early once every target for that source is settled.
Fast bulk input parsing, heapq, adjacency as lists of (to, w).
"""
import sys
import os
import heapq

INF = None  # use None as "unreached" sentinel in dist arrays


def solve_bytes(data: bytes) -> bytes:
    if not data:
        return b""
    it = iter(data.split())
    try:
        n = int(next(it))
    except StopIteration:
        return b""
    m = int(next(it))
    q = int(next(it))

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it)); v = int(next(it)); w = int(next(it))
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))

    queries = []
    for _ in range(q):
        s = int(next(it)); t = int(next(it))
        queries.append((s, t))

    out = ["-1"] * q

    # Group query indices by source.
    by_src = {}
    for idx, (s, t) in enumerate(queries):
        if 0 <= s < n and 0 <= t < n:
            by_src.setdefault(s, []).append((idx, t))
        # out-of-range s/t stays -1

    for s, lst in by_src.items():
        # Targets still needed for this source.
        need = {}
        for idx, t in lst:
            need.setdefault(t, []).append(idx)
        if s in need:
            for idx in need.pop(s):
                out[idx] = "0"
        if not need:
            continue

        dist = [None] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(need)
        while heap and remaining:
            d, u = heapq.heappop(heap)
            if dist[u] != d:
                continue
            if u in need:
                for idx in need.pop(u):
                    out[idx] = str(d)
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv is None or nd < dv:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))

    return ("\n".join(out) + "\n").encode()


def main(argv):
    if len(argv) >= 3:
        with open(argv[1], "rb") as f:
            data = f.read()
        res = solve_bytes(data)
        with open(argv[2], "wb") as f:
            f.write(res)
        return 0

    # File mode: /input/<id>.in -> /output/<id>.out
    in_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(in_dir):
        names = sorted(fn for fn in os.listdir(in_dir) if fn.endswith(".in"))
        if names:
            os.makedirs(out_dir, exist_ok=True)
            for fn in names:
                with open(os.path.join(in_dir, fn), "rb") as f:
                    data = f.read()
                res = solve_bytes(data)
                with open(os.path.join(out_dir, fn[:-3] + ".out"), "wb") as f:
                    f.write(res)
            return 0

    # stdin / stdout fallback
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(solve_bytes(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
