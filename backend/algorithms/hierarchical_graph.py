"""两级分层图：上层枢纽图（城市/机场/铁路），下层城市内路网。

跨城路线先在上层枢纽图规划，再下钻各城市内部路径拼接。
"""

from .graph import Graph
from .dijkstra import shortest_path, reconstruct_path, dijkstra


class HierarchicalGraph:
    def __init__(self):
        # 上层：节点为城市 id，边为城际交通（航线/铁路）
        self.hub = Graph(directed=True)
        # 下层: {city_id: Graph}
        self.city_graphs = {}

    def register_city(self, city_id, **attrs):
        self.hub.add_vertex(city_id, **attrs)
        if city_id not in self.city_graphs:
            self.city_graphs[city_id] = Graph()

    def add_intercity_edge(self, city_a, city_b, weight, **meta):
        self.hub.add_edge(city_a, city_b, weight, **meta)

    def city(self, city_id):
        return self.city_graphs[city_id]

    def intercity_route(self, city_a, city_b):
        """上层枢纽图上的城市序列（跨城骨架）。"""
        return shortest_path(self.hub, city_a, city_b)

    def intra_city_route(self, city_id, start_spot, end_spot):
        """单个城市内部两点路径。"""
        graph = self.city_graphs[city_id]
        if not graph.has_vertex(start_spot) or not graph.has_vertex(end_spot):
            return {'path': [], 'cost': float('inf')}
        return shortest_path(graph, start_spot, end_spot)

    def cross_city_route(self, start_city, start_spot, end_city, end_spot):
        """跨城路线：城市内 → 枢纽序列 → 城市内 拼接。

        骨架实现：首尾城市内部路径 + 中间枢纽城市序列。
        """
        hub_result = self.intercity_route(start_city, end_city)
        segments = []
        if start_city == end_city:
            return self.intra_city_route(start_city, start_spot, end_spot)
        first = self.intra_city_route(start_city, start_spot,
                                      self._city_exit(start_city))
        last = self.intra_city_route(end_city,
                                     self._city_entry(end_city), end_spot)
        segments.append(first)
        segments.append({'path': hub_result['path'],
                         'cost': hub_result['cost'], 'type': 'hub'})
        segments.append(last)
        total_cost = sum(s['cost'] for s in segments
                         if s['cost'] != float('inf'))
        return {'segments': segments, 'total_cost': total_cost}

    def _city_exit(self, city_id):
        # 约定城市内以 '城市ID:HUB' 作为接驳枢纽节点
        return f'{city_id}:HUB'

    def _city_entry(self, city_id):
        return f'{city_id}:HUB'
