import random
from io import BytesIO
from statistics import median
from time import process_time_ns

from main import mst
from test_mst import encode


def run(kind, n, m):
    rng = random.Random(42)
    k = n - (kind == "disconnected")
    edges = [(i-1, i, 1) for i in range(1, k)]
    edges.extend((rng.randrange(k), rng.randrange(k),
                  1 if kind == "equal" else rng.randint(2, 10**9))
                 for _ in range(m - len(edges)))
    rng.shuffle(edges)
    data = encode(n, edges)
    del edges
    times = []
    for _ in range(6):
        stream = BytesIO(data)
        start = process_time_ns()
        result = mst(stream)
        times.append((process_time_ns() - start) / 1e6)
        if result != (-1 if k < n else n - 1):
            raise AssertionError((kind, result))
    print(kind, n, m, round(median(times[1:]), 2), "ms", flush=True)


if __name__ == "__main__":
    run("sparse", 100000, 200000)
    run("dense", 1000, 500000)
    run("equal", 100000, 300000)
    run("disconnected", 100000, 300000)
