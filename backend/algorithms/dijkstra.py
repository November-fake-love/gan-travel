"""Dijkstra 单源最短路径，基于手写 MinHeap，支持惰性删除与提前终止。"""

from .heap import MinHeap

INF = float('inf')


def dijkstra(graph, start, goal=None):
    dist = {v: INF for v in graph.vertices()}
    prev = {v: None for v in graph.vertices()}
    settled = set()
    visited_count = 0

    dist[start] = 0
    heap = MinHeap()
    heap.push(0, start)

    while not heap.is_empty():
        d, u = heap.pop()
        if u in settled:
            continue
        settled.add(u)
        visited_count += 1
        if goal is not None and u == goal:
            break
        for v, w, _ in graph.neighbors(u):
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heap.push(nd, v)

    return {
        'dist': dist,
        'prev': prev,
        'visited_count': visited_count,
    }


def reconstruct_path(prev, goal):
    if prev.get(goal) is None and goal is not None:
        return []
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path


def shortest_path(graph, start, goal):
    result = dijkstra(graph, start, goal)
    path = reconstruct_path(result['prev'], goal)
    return {
        'path': path,
        'cost': result['dist'][goal],
        'visited_count': result['visited_count'],
    }
