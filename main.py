import sys


def mst(stream):
    read = stream.readline
    n, m = map(int, read().split())
    if n <= 1:
        return 0
    if m < n - 1:
        return -1

    bits = (n - 1).bit_length()
    mask = (1 << bits) - 1
    shift = bits * 2
    edges = []
    for _ in range(m):
        u, v, w = map(int, read().split())
        if u != v:
            edges.append((w << shift) | (u << bits) | v)
    if len(edges) < n - 1:
        return -1
    # An equal-weight graph can use any spanning tree.
    first = edges[0] >> shift
    if any(x >> shift != first for x in edges):
        edges.sort()

    parent = [-1] * n
    left = n - 1
    total = 0
    for edge in edges:
        a = (edge >> bits) & mask
        b = edge & mask
        while parent[a] >= 0:
            p = parent[a]
            if parent[p] >= 0:
                parent[a] = parent[p]
            a = p
        while parent[b] >= 0:
            p = parent[b]
            if parent[p] >= 0:
                parent[b] = parent[p]
            b = p
        if a == b:
            continue
        if parent[a] > parent[b]:
            a, b = b, a
        parent[a] += parent[b]
        parent[b] = a
        total += edge >> shift
        left -= 1
        if not left:
            return total
    return -1


if __name__ == "__main__":
    print(mst(sys.stdin.buffer))
