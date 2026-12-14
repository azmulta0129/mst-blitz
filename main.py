from glob import glob


def main():
    path = glob('/input/*')[0]
    data = list(map(int, open(path, 'rb').read().split()))
    n = data[0]
    # Pack each edge into one integer (weight, u, v); vertex ids are
    # < 65536 because n <= 50000, so sorting sorts by weight first.
    edges = sorted((w << 32) | (u << 16) | v
                   for w, u, v in zip(data[4::3], data[2::3], data[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for edge in edges:
        u = edge >> 16 & 65535
        v = edge & 65535
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += edge >> 32
            taken += 1
            if taken == n - 1:
                break
    answer = total if taken == n - 1 else -1
    open('/output/' + path[7:-3] + '.out', 'w').write(str(answer) + '\n')


main()
