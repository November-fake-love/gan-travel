"""地理计算工具：经纬度球面距离与平面距离。"""

import math

EARTH_RADIUS_KM = 6371.0088


def haversine_km(lon1, lat1, lon2, lat2):
    """Haversine 公式计算两个经纬度坐标间的球面距离（公里）。"""
    rlat1, rlat2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2
         + math.cos(rlat1) * math.cos(rlat2) * math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return EARTH_RADIUS_KM * c


def euclidean(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)


def heuristic_km(spot_a, spot_b):
    """A* 启发函数：两景点间直线球面距离。"""
    return haversine_km(spot_a['lon'], spot_a['lat'],
                        spot_b['lon'], spot_b['lat'])
