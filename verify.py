import heapq
import io
import random
import statistics
import sys
import time
import baseline
import main


def prim(n, edges):
    adj = [[] for _ in range(n)]
    for a, b, w in edges:
        adj[a].append((w, b))
        adj[b].append((w, a))
    queue = [(0, 0)]
    seen = set()
    total = 0
    while queue:
        w, u = heapq.heappop(queue)
        if u in seen:
            continue
        seen.add(u)
        total += w
        for edge in adj[u]:
            if edge[1] not in seen:
                heapq.heappush(queue, edge)
    return total if len(seen) == n else -1


def encode(n, edges):
    return (f"{n} {len(edges)}\n" + "".join(
        f"{a} {b} {w}\n" for a, b, w in edges)).encode()


def graph(seed, n, m, span, mode):
    rng = random.Random(seed)
    limit = n - 1 if mode == "isolated" else n
    def weight():
        return rng.randrange(span) - span // 2
    edges = [] if mode == "free" else [
        (i, rng.randrange(i), weight()) for i in range(1, limit)]
    edges.extend((rng.randrange(limit), rng.randrange(limit), weight())
                 for _ in range(m - len(edges)))
    rng.shuffle(edges)
    return edges


def check(n, edges):
    expected = prim(n, edges)
    data = encode(n, edges)
    for solver in (baseline, main):
        actual = solver.solve(io.BytesIO(data))
        if actual != expected:
            raise AssertionError((solver, actual, expected, data[:300]))
    return data


if __name__ == "__main__":
    print(sys.version)
    for i in range(3000):
        n = 1 + i % 67
        mode = ("tree", "free", "isolated")[i % 3] if n > 1 else "free"
        check(n, graph(i, n, i * 37 % (8*n), (1, 4, 10**9, 2**100)[i%4], mode))
    print("3000 comparisons passed")
    for name, n, m, span in [
            ("sparse", 50000, 100000, 10**9),
            ("dense", 800, 300000, 10**9),
            ("ties", 30000, 200000, 8),
            ("equal", 30000, 200000, 1),
            ("isolated", 50000, 200000, 10**9)]:
        data = check(n, graph(42, n, m, span, name))
        times = {baseline: [], main: []}
        for i in range(5):
            for solver in list(times)[::1 if i%2 else -1]:
                stream = io.BytesIO(data)
                start = time.process_time_ns()
                solver.solve(stream)
                times[solver].append(round((time.process_time_ns()-start)/1e6, 2))
        for solver, values in times.items():
            print(name, n, m, solver.__name__, statistics.median(values), values, flush=True)
