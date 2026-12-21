"""手写数据结构与算法内核（独立于 Web 框架，可单独运行与测试）。"""

from .heap import MinHeap
from .graph import Graph
from .dijkstra import dijkstra, shortest_path, reconstruct_path
from .astar import astar
from .floyd import floyd
from .spatial_index import GridSpatialIndex
from .partition import GraphPartition
from .hierarchical_graph import HierarchicalGraph
from .comment_tree import CommentTree
from .union_find import UnionFind
from .trie import Trie
from .feed_queue import LinkedList, Queue, Stack
from .sorting import quick_sort, heap_sort, top_k
from .geo_utils import haversine_km

__all__ = [
    'MinHeap', 'Graph', 'dijkstra', 'shortest_path', 'reconstruct_path',
    'astar', 'floyd', 'GridSpatialIndex', 'GraphPartition',
    'HierarchicalGraph', 'CommentTree', 'UnionFind', 'Trie',
    'LinkedList', 'Queue', 'Stack', 'quick_sort', 'heap_sort',
    'top_k', 'haversine_km',
]
