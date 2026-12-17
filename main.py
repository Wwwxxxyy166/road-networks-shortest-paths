from heapq import heappop, heappush
from os import listdir


def solve(data):
    a = list(map(int, data.split()))
    if not a:
        return ""
    i = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(a[0]):
        n = a[i]
        m = a[i + 1]
        s = a[i + 2]
        i += 3
        adj = [[] for _ in range(n)]
        # Hubs are read after the edges are stored; remember where.
        hub_at = i
        i += s
        for j in range(i, i + 3 * m, 3):
            adj[a[j]].append((a[j + 1], a[j + 2]))
        i += 3 * m
        # Multi-source Dijkstra (weights are non-negative, zero allowed).
        # Heap entries pack (distance, node) into one int, (d << 13) | u,
        # valid since N <= 5000 < 8192; int entries beat tuples in heapq.
        dist = [1 << 62] * n
        heap = []
        for h in a[hub_at:hub_at + s]:
            if dist[h]:
                dist[h] = 0
                push(heap, h)
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"



def main():
    try:
        name = listdir("/input")[0]
    except Exception:
        name = None
    if name is None:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        result = solve(f.read())
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(result)


main()
