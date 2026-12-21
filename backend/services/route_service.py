"""路线规划业务层：从数据库构建图，调用手写算法内核求解。"""

import json
import os

from algorithms import (Graph, shortest_path, astar, floyd,
                        HierarchicalGraph, haversine_km)
from models import City, Spot

DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))


def _load_edges():
    path = os.path.join(DATA_DIR, 'city_edges.json')
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def build_city_graph(city_code):
    city = City.query.filter_by(code=city_code).first()
    if city is None:
        return None
    graph = Graph()
    spots = Spot.query.filter_by(city_id=city.id).all()
    for spot in spots:
        graph.add_vertex(spot.name, lon=spot.lon, lat=spot.lat)
    for edge in _load_edges().get(city_code, []):
        if graph.has_vertex(edge['from']) and graph.has_vertex(edge['to']):
            graph.add_edge(edge['from'], edge['to'], edge['weight'])
    return graph


def plan_intra(city_code, start, goal, algorithm='dijkstra'):
    graph = build_city_graph(city_code)
    if graph is None or not graph.has_vertex(start) or not graph.has_vertex(goal):
        return {'error': '景点或城市不存在', 'path': []}
    if algorithm == 'astar':
        result = astar(graph, start, goal)
    elif algorithm == 'floyd':
        table = floyd(graph)
        from algorithms.floyd import reconstruct
        path = reconstruct(table, start, goal)
        result = {'path': path,
                  'cost': table['dist'][table['index'][start]][table['index'][goal]],
                  'visited_count': len(table['vertices'])}
    else:
        result = shortest_path(graph, start, goal)
    result['algorithm'] = algorithm
    return result


def build_hub_graph():
    """上层枢纽图：城市为节点，边权用球面距离（演示）。"""
    hg = HierarchicalGraph()
    cities = City.query.all()
    for city in cities:
        hg.register_city(city.code, lon=city.lon, lat=city.lat)
    for i, a in enumerate(cities):
        for b in cities[i + 1:]:
            d = haversine_km(a.lon, a.lat, b.lon, b.lat)
            hg.add_intercity_edge(a.code, b.code, d)
            hg.add_intercity_edge(b.code, a.code, d)
    return hg


def plan_intercity(start_code, goal_code):
    hg = build_hub_graph()
    if start_code not in hg.city_graphs or goal_code not in hg.city_graphs:
        return {'error': '城市不存在', 'path': []}
    result = hg.intercity_route(start_code, goal_code)
    result['algorithm'] = 'hub_dijkstra'
    return result
