import os
import sys
from operator import itemgetter


def solve(stream):
    n, m = map(int, stream.readline().split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    numbers = map(int, stream.read().split())
    edges = list(zip(numbers, numbers, numbers))
    del numbers
    weight = itemgetter(2)
    batches = [edges]
    if m > 6 * n and m >= 1024:
        # Estimate a cutoff near the lightest 3n edges. Sampling only
        # affects work order. Every heavier edge remains available.
        sample = sorted(e[2] for e in edges[::m // 1024])
        cutoff = sample[len(sample) * 3 * n // m]
        if cutoff < sample[-1]:
            batches = [[e for e in edges if e[2] <= cutoff], None]

    parent = [-1] * n
    total = 0
    needed = n - 1
    for batch in batches:
        if batch is None:
            batch = [e for e in edges if e[2] > cutoff]
        batch.sort(key=weight)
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
