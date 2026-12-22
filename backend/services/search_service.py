"""搜索业务层：Trie 前缀检索 + 网格空间索引。"""

from algorithms import Trie, GridSpatialIndex
from models import Spot

_trie = None
_index = None


def _ensure():
    global _trie, _index
    if _trie is not None:
        return
    _trie = Trie()
    _index = GridSpatialIndex(cell_size=0.5)
    for spot in Spot.query.all():
        _trie.insert(spot.name, value=spot.id)
        _index.insert(spot.id, spot.lon, spot.lat)


def suggest(keyword, limit=10):
    """Trie 前缀匹配返回名称，业务层组装 id/城市，供前端点击直达详情。"""
    _ensure()
    names = _trie.suggest(keyword, limit)
    if not names:
        return []
    spots = Spot.query.filter(Spot.name.in_(names)).all()
    order = {name: i for i, name in enumerate(names)}
    spots.sort(key=lambda s: order.get(s.name, len(names)))
    return [
        {
            'id': s.id,
            'name': s.name,
            'city': s.city.name if s.city else '',
            'lon': s.lon,
            'lat': s.lat,
        }
        for s in spots
    ]


def spots_in_window(min_lon, min_lat, max_lon, max_lat):
    _ensure()
    return _index.query_window(min_lon, min_lat, max_lon, max_lat)


def nearest_spots(lon, lat, k=5):
    _ensure()
    return _index.nearest(lon, lat, k)


def reset():
    # 数据变更后重建索引
    global _trie, _index
    _trie = _index = None
