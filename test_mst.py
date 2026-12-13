import heapq
import random
import subprocess
import sys
import unittest
from io import BytesIO

from main import mst


def encode(n, edges):
    return (f"{n} {len(edges)}\n" +
            "".join(f"{a} {b} {w}\n" for a, b, w in edges)).encode()


def prim(n, edges):
    adj = [[] for _ in range(n)]
    for a, b, w in edges:
        adj[a].append((w, b))
        adj[b].append((w, a))
    seen = set()
    queue = [(0, 0)]
    total = 0
    while queue:
        w, u = heapq.heappop(queue)
        if u in seen:
            continue
        total += w
        seen.add(u)
        for item in adj[u]:
            heapq.heappush(queue, item)
    return total if len(seen) == n else -1


class Tests(unittest.TestCase):
    def test_equal_weight_components(self):
        # Enough edges even after filtering loops, but two separate components.
        edges = [(0, 1, 6), (1, 2, 6), (2, 0, 6), (3, 4, 6), (4, 4, 0)]
        self.assertEqual(mst(BytesIO(encode(5, edges))), -1)
        edges.append((2, 3, 6))
        self.assertEqual(mst(BytesIO(encode(5, edges))), 24)

    def test_late_cheaper_parallel_edge(self):
        # A long equal prefix must not trigger premature termination.
        chain = [(v, v + 1, 20) for v in range(32)]
        chain.append((32, 31, 0))
        self.assertEqual(mst(BytesIO(encode(33, chain))), 620)

    def test_contest_limits(self):
        n = 50_000
        weight = 2 * 10**18
        edges = [(i - 1, i, weight) for i in range(1, n)]
        edges.extend((0, i, weight + 1) for i in range(n))
        edges.append((0, n - 1, weight - 1))
        self.assertEqual(len(edges), 100_000)
        self.assertEqual(mst(BytesIO(encode(n, edges))), (n - 1) * weight - 1)

    def test_cli(self):
        for data, answer in [
            (b"1 0", 0), (b"3 1\n0 1 4", -1),
            (b"3 3\n0 1 1\n0 1 2\n2 2 -4", -1),
            (b"3 4\r\n0 1 9\n1 0 -3\n1 2 1\n0 2 5", -2),
            (b"2 1\n0 1 999999999999999999999", 10**21 - 1),
        ]:
            p = subprocess.run([sys.executable, "main.py"], input=data,
                               capture_output=True, check=True, timeout=10)
            self.assertEqual(p.stdout.splitlines(), [str(answer).encode()])

    def test_random(self):
        rng = random.Random(20261213)
        for i in range(1000):
            n = rng.randint(1, 60)
            size = max(1, n - 1) if i % 4 == 0 else n
            edges = [(rng.randrange(size), rng.randrange(size),
                      7 if i % 5 == 0 else rng.randint(-100, 100))
                     for _ in range(rng.randrange(6*n))]
            if i % 2:
                edges.extend((j, rng.randrange(j), rng.randint(-5, 5))
                             for j in range(1, n))
            with self.subTest(case=i):
                self.assertEqual(mst(BytesIO(encode(n, edges))), prim(n, edges))
        print("1000 random comparisons, seed 20261213")


if __name__ == "__main__":
    unittest.main(verbosity=2)
