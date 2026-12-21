"""手写经纬度网格空间索引（R 树思想的简化实现）。

按固定经纬度步长把地球切分为网格桶，支持窗口查询与近邻查询。
"""

from collections import defaultdict
from .geo_utils import haversine_km


class GridSpatialIndex:
    def __init__(self, cell_size=0.5):
        # cell_size 单位为度，约 50km 量级
        self.cell_size = cell_size
        self._cells = defaultdict(list)
        self._coords = {}

    def _key(self, lon, lat):
        return (int(lon // self.cell_size), int(lat // self.cell_size))

    def insert(self, item, lon, lat):
        self._cells[self._key(lon, lat)].append(item)
        self._coords[item] = (lon, lat)

    def remove(self, item):
        if item in self._coords:
            lon, lat = self._coords.pop(item)
            bucket = self._cells[self._key(lon, lat)]
            if item in bucket:
                bucket.remove(item)

    def query_window(self, min_lon, min_lat, max_lon, max_lat):
        results = []
        c0 = int(min_lon // self.cell_size)
        c1 = int(max_lon // self.cell_size)
        r0 = int(min_lat // self.cell_size)
        r1 = int(max_lat // self.cell_size)
        for cx in range(c0, c1 + 1):
            for ry in range(r0, r1 + 1):
                for item in self._cells.get((cx, ry), []):
                    lon, lat = self._coords[item]
                    if min_lon <= lon <= max_lon and min_lat <= lat <= max_lat:
                        results.append(item)
        return results

    def nearest(self, lon, lat, k=1):
        candidates = []
        for item, (ilon, ilat) in self._coords.items():
            d = haversine_km(lon, lat, ilon, ilat)
            candidates.append((d, item))
        candidates.sort(key=lambda x: x[0])
        return [(item, d) for d, item in candidates[:k]]

    def __len__(self):
        return len(self._coords)
