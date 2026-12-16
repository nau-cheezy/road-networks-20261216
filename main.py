import os
from _heapq import heappop, heappush
from itertools import islice

INF = 10 ** 12
WMASK = (1 << 20) - 1  # road lengths are at most 10**6 < 2**20


def solve(data):
    parts = data.split()
    if not parts:
        return b""
    # Stream the integers: map/zip pull them in C, so no list of every
    # number in the file is ever built.
    it = map(int, parts)
    t = next(it)
    out = []
    append_out = out.append
    push = heappush
    pop = heappop
    for _ in range(t):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = [next(it) for _ in range(s)]
        if s == n:
            # Every node is a hub: all distances are 0, skip the roads.
            list(islice(it, 3 * m))
            append_out(f"{n} 0")
            continue
        if m == 0:
            append_out(f"{s} 0")
            continue
        adj = [[] for _ in range(n)]
        seg = islice(it, 3 * m)
        # Pack each road as (v << 20) | w in one small int; a road back
        # to its own node can never shorten anything (w >= 0).
        for u, v, w in zip(seg, seg, seg):
            if u != v:
                adj[u].append((v << 20) | w)
        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        # Packed heap entries (distance << 13) | node, since n <= 5000
        # < 8192. The hubs start at distance 0, so their sorted list is
        # already a valid heap.
        heap = sorted(hubs)
        while heap:
            entry = pop(heap)
            d = entry >> 13
            u = entry & 8191
            if d != dist[u]:
                continue
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & WMASK)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        unreachable = dist.count(INF)
        total = sum(dist) - INF * unreachable
        append_out(f"{n - unreachable} {total}")
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        # Local sample check only; the grader always provides /input/<id>.in.
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
