import sys


def solve(stream):
    n, m = map(int, stream.readline().split())
    edges = []
    for line in stream:
        u, v, w = map(int, line.split())
        edges.append((w, u, v))
    edges.sort()
    parent = [-1] * n
    total = 0
    needed = n - 1
    for w, a, b in edges:
        while parent[a] >= 0:
            a = parent[a]
        while parent[b] >= 0:
            b = parent[b]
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
    return -1 if needed else total


if __name__ == "__main__":
    print(solve(sys.stdin.buffer))
