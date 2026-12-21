from algorithms import (Graph, shortest_path, astar, MinHeap, Trie,
                        UnionFind, quick_sort, haversine_km)


def _sample_graph():
    g = Graph()
    for a, b, w in [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1),
                    ('B', 'D', 3), ('C', 'D', 5), ('D', 'E', 2)]:
        g.add_edge(a, b, w)
    return g


def test_heap_order():
    h = MinHeap()
    for p in [5, 1, 3, 2, 4]:
        h.push(p)
    assert [h.pop()[0] for _ in range(5)] == [1, 2, 3, 4, 5]


def test_dijkstra():
    r = shortest_path(_sample_graph(), 'A', 'E')
    assert r['path'][0] == 'A' and r['path'][-1] == 'E'
    assert r['cost'] == 8


def test_trie():
    t = Trie()
    t.insert('abc')
    assert t.search('abc')
    assert not t.search('ab')
    assert t.starts_with('ab')


def test_union_find():
    uf = UnionFind(['x', 'y'])
    uf.union('x', 'y')
    assert uf.connected('x', 'y')


def test_quick_sort():
    assert quick_sort([3, 1, 2]) == [1, 2, 3]


def test_haversine_positive():
    assert haversine_km(0, 0, 1, 1) > 0
