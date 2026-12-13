import os
import sys
from operator import itemgetter


def edge_blocks(stream):
    # Complete the last edge before splitting each block into triples.
    while block := stream.read(131072):
        if not block.endswith(b"\n"):
            block += stream.readline()
        numbers = map(int, block.split())
        yield zip(numbers, numbers, numbers)


def ordered_batches(stream, n, m):
    # With n-1 edges, every edge is mandatory if the graph is connected.
    # The union count still detects cycles, parallel edges and self-loops.
    if m == n - 1:
        yield from edge_blocks(stream)
        return

    edges = []
    for block in edge_blocks(stream):
        edges.extend(block)
    weight = itemgetter(2)
    if m > 6 * n and m >= 1024:
        # Estimate a cutoff near the lightest 3n edges. Sampling only
        # affects work order. Every heavier edge remains available.
        sample = sorted(e[2] for e in edges[::m // 1024])
        cutoff = sample[len(sample) * 3 * n // m]
        if cutoff < sample[-1]:
            yield sorted((e for e in edges if e[2] <= cutoff), key=weight)
            edges = [e for e in edges if e[2] > cutoff]
    edges.sort(key=weight)
    yield edges


def solve(stream):
    n, m = map(int, stream.readline().split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    parent = [-1] * n
    total = 0
    needed = n - 1
    for batch in ordered_batches(stream, n, m):
        for a, b, w in batch:
            while (p := parent[a]) >= 0:
                if parent[p] >= 0:
                    p = parent[a] = parent[p]
                a = p
            while (p := parent[b]) >= 0:
                if parent[p] >= 0:
                    p = parent[b] = parent[p]
                b = p
            if a == b:
                continue
            if parent[a] > parent[b]:
                a, b = b, a
            parent[a] += parent[b]
            parent[b] = a
            total += w
            needed -= 1
            if not needed:
                return total
    return -1


def run(source="/input", target="/output"):
    name = next(f for f in os.listdir(source) if f.endswith(".in"))
    with open(os.path.join(source, name), "rb") as stream:
        answer = solve(stream)
    with open(os.path.join(target, name[:-3] + ".out"), "w") as out:
        print(answer, file=out)


if __name__ == "__main__":
    if os.path.isdir("/input"):
        run()
    else:
        print(solve(sys.stdin.buffer))
