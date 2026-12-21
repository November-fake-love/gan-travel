"""邻接表带权图，支持有向/无向边，顶点可挂载坐标等属性。"""


class Edge:
    __slots__ = ('to', 'weight', 'meta')

    def __init__(self, to, weight, meta=None):
        self.to = to
        self.weight = weight
        self.meta = meta or {}

    def __repr__(self):
        return f'Edge(to={self.to!r}, weight={self.weight})'


class Graph:
    def __init__(self, directed=False):
        self._adj = {}
        self._attrs = {}
        self.directed = directed

    def add_vertex(self, vertex, **attrs):
        if vertex not in self._adj:
            self._adj[vertex] = []
        if vertex not in self._attrs:
            self._attrs[vertex] = {}
        if attrs:
            self._attrs[vertex].update(attrs)

    def has_vertex(self, vertex):
        return vertex in self._adj

    def add_edge(self, src, dst, weight, **meta):
        self.add_vertex(src)
        self.add_vertex(dst)
        self._adj[src].append(Edge(dst, weight, meta))
        if not self.directed:
            self._adj[dst].append(Edge(src, weight, meta))

    def remove_edge(self, src, dst):
        self._adj[src] = [e for e in self._adj[src] if e.to != dst]
        if not self.directed:
            self._adj[dst] = [e for e in self._adj[dst] if e.to != src]

    def neighbors(self, vertex):
        return [(e.to, e.weight, e.meta) for e in self._adj[vertex]]

    def weight(self, src, dst):
        for e in self._adj[src]:
            if e.to == dst:
                return e.weight
        return None

    def get_attrs(self, vertex):
        return self._attrs.get(vertex, {})

    def vertices(self):
        return list(self._adj.keys())

    def edge_count(self):
        total = sum(len(v) for v in self._adj.values())
        return total if self.directed else total // 2

    def degree(self, vertex):
        return len(self._adj[vertex])
