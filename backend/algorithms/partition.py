"""图分区管理：每个城市/区域是一个独立 Graph 分片，分片间通过边界节点连接。"""

from .graph import Graph


class GraphPartition:
    def __init__(self):
        self._partitions = {}
        # border 登记: {partition_id: set(vertex)}
        self._borders = {}

    def add_partition(self, partition_id, directed=False):
        if partition_id not in self._partitions:
            self._partitions[partition_id] = Graph(directed=directed)
            self._borders[partition_id] = set()
        return self._partitions[partition_id]

    def get_partition(self, partition_id):
        return self._partitions.get(partition_id)

    def mark_border(self, partition_id, vertex):
        self._borders[partition_id].add(vertex)

    def borders(self, partition_id):
        return self._borders.get(partition_id, set())

    def partition_ids(self):
        return list(self._partitions.keys())

    def locate(self, vertex):
        """返回包含该顶点的分区 id。"""
        for pid, graph in self._partitions.items():
            if graph.has_vertex(vertex):
                return pid
        return None
