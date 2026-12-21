"""Floyd-Warshall 多源最短路径，仅适用于城市级小图。"""

INF = float('inf')


def floyd(graph):
    verts = graph.vertices()
    idx = {v: i for i, v in enumerate(verts)}
    n = len(verts)

    dist = [[INF] * n for _ in range(n)]
    nxt = [[None] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u in verts:
        for v, w, _ in graph.neighbors(u):
            i, j = idx[u], idx[v]
            if w < dist[i][j]:
                dist[i][j] = w
                nxt[i][j] = v

    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
                    nxt[i][j] = nxt[i][k]
    return {'vertices': verts, 'index': idx, 'dist': dist, 'next': nxt}


def reconstruct(table, start, goal):
    i = table['index'][start]
    j = table['index'][goal]
    if table['next'][i][j] is None:
        return [] if start != goal else [start]
    path = [start]
    cur = start
    while cur != goal:
        cur = table['next'][table['index'][cur]][j]
        if cur is None:
            return []
        path.append(cur)
    return path
