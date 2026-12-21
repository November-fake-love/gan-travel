"""A* 启发式搜索，启发函数为经纬度球面直线距离。

要求图顶点通过 attrs 挂载 lon/lat。
"""

from .heap import MinHeap
from .geo_utils import haversine_km

INF = float('inf')


def astar(graph, start, goal):
    g_score = {v: INF for v in graph.vertices()}
    prev = {v: None for v in graph.vertices()}
    closed = set()
    visited_count = 0

    g_score[start] = 0
    goal_attrs = graph.get_attrs(goal)
    heap = MinHeap()
    heap.push(_h(graph, start, goal_attrs), start)

    while not heap.is_empty():
        _, u = heap.pop()
        if u in closed:
            continue
        closed.add(u)
        visited_count += 1
        if u == goal:
            break
        for v, w, _ in graph.neighbors(u):
            tentative = g_score[u] + w
            if tentative < g_score[v]:
                g_score[v] = tentative
                prev[v] = u
                f = tentative + _h(graph, v, goal_attrs)
                heap.push(f, v)

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    if not path or path[0] != start:
        return {'path': [], 'cost': INF, 'visited_count': visited_count}
    return {
        'path': path,
        'cost': g_score[goal],
        'visited_count': visited_count,
    }


def _h(graph, vertex, goal_attrs):
    attrs = graph.get_attrs(vertex)
    if 'lon' not in attrs or 'lon' not in goal_attrs:
        return 0
    return haversine_km(attrs['lon'], attrs['lat'],
                        goal_attrs['lon'], goal_attrs['lat'])
