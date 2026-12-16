#!/usr/bin/env python3
"""Road networks: multi-source Dijkstra per map.

Input: T; per map N M S, S hub indices, M directed roads u v w.
Output per map: "count sum" (reachable nodes incl. hubs, sum of
shortest distances from the nearest hub).
Reads /input/<id>.in (env MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
override); stdin/stdout fallback if no .in file exists.
"""
import os
import sys
from _heapq import heappop, heappush

INF = 1 << 62

# Packed ints: edge = (v << 20) | w   (w <= 10^6 < 2^20)
#              heap entry = (dist << 13) | u   (n <= 5000 < 2^13)
def _dijkstra(n, adj, hubs):
    dist = [INF] * n
    heap = []
    push, pop = heappush, heappop
    for h in hubs:
        if 0 <= h < n and dist[h]:
            dist[h] = 0
            push(heap, h)
    while heap:
        packed = pop(heap)
        u = packed & 8191
        d = packed >> 13
        if d != dist[u]:
            continue
        for e in adj[u]:
            v = e >> 20
            nd = d + (e & 1048575)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    count = 0
    total = 0
    for d in dist:
        if d != INF:
            count += 1
            total += d
    return count, total

def solve_map(n, m, hubs, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v << 20) | w)
    return _dijkstra(n, adj, hubs)

def solve(data):
    """data: bytes of whitespace-separated ints. Returns output text."""
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]; pos += 1
    out = []
    for _ in range(t):
        if pos + 2 >= len(nums):
            break
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]; pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        # Local bindings; self/parallel/zero edges need no special case:
        # Dijkstra's strict-improvement test discards useless relaxations.
        for i in range(pos, min(end, len(nums) - 2), 3):
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            if 0 <= u < n and 0 <= v < n:
                adj[u].append((v << 20) | w)
        pos = end
        count, total = _dijkstra(n, adj, hubs)
        out.append("%d %d" % (count, total))
    return "\n".join(out) + ("\n" if out else "")

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    try:
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        names = []
    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        result = solve(fh.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)

if __name__ == "__main__":
    main()
