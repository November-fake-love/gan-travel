# -*- coding: utf-8 -*-
"""数据库初始化脚本：生成城市内边、写入城市/景点/用户/视频。

运行：cd backend && python3 -m data.seed
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from models import db, User, City, Spot, Video
from algorithms import haversine_km
from data.seed_data import CITIES, SPOTS, VIDEOS

BAIKE = 'https://baike.baidu.com/item/'


def build_edges():
    """每个景点连接最近的 2 个景点，用球面距离作边权，保证图连通。"""
    edges = {}
    for city_code, spots in SPOTS.items():
        pairs = set()
        records = [(name, lon, lat) for name, lon, lat, *_ in spots]
        for name, lon, lat in records:
            dists = []
            for other, olon, olat in records:
                if other == name:
                    continue
                dists.append((haversine_km(lon, lat, olon, olat), other))
            dists.sort()
            for d, other in dists[:2]:
                key = tuple(sorted((name, other)))
                pairs.add(key)
        edges[city_code] = [
            {'from': a, 'to': b,
             'weight': _distance(a, b, records)}
            for a, b in sorted(pairs)
        ]
    out = os.path.join(os.path.dirname(__file__), 'city_edges.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(edges, f, ensure_ascii=False, indent=2)
    return edges


def _distance(a, b, records):
    coord = {name: (lon, lat) for name, lon, lat in records}
    lon1, lat1 = coord[a]
    lon2, lat2 = coord[b]
    return round(haversine_km(lon1, lat1, lon2, lat2), 2)


def run():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        demo = User(username='demo', password_hash='123456', bio='演示账号')
        db.session.add(demo)

        city_objs = {}
        for c in CITIES:
            city = City(**c)
            db.session.add(city)
            city_objs[c['code']] = city
        db.session.flush()

        build_edges()

        for city_code, spots in SPOTS.items():
            for (name, lon, lat, category, tags,
                 description, rating) in spots:
                db.session.add(Spot(
                    name=name, city_id=city_objs[city_code].id,
                    category=category, tags=tags, lon=lon, lat=lat,
                    description=description, rating=rating,
                    wiki_url=BAIKE + name,
                ))

        db.session.flush()
        for title, url, city_code in VIDEOS:
            spot = Spot.query.filter_by(
                city_id=city_objs[city_code].id).first()
            db.session.add(Video(
                user_id=demo.id, spot_id=spot.id if spot else None,
                title=title, url=url, likes=0,
            ))

        db.session.commit()
        print('种子数据写入完成：城市 %d，景点 %d，视频 %d' % (
            len(CITIES),
            sum(len(v) for v in SPOTS.values()), len(VIDEOS)))


if __name__ == '__main__':
    run()
