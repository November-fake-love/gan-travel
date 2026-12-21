# -*- coding: utf-8 -*-
"""启动引导：数据库为空时自动导入种子数据，已有数据则跳过，保证部署后免手动建库。"""

from models import db, User, City, Spot, Video
from data.seed_data import CITIES, SPOTS, VIDEOS

WIKI = 'https://zh.wikipedia.org/wiki/'


def ensure_seed_data():
    """在应用上下文中调用。返回 True 表示本次执行了导入，False 表示数据已存在。"""
    if City.query.count() > 0:
        return False

    demo = User(username='demo', password_hash='123456', bio='演示账号')
    db.session.add(demo)

    city_objs = {}
    for c in CITIES:
        city = City(**c)
        db.session.add(city)
        city_objs[c['code']] = city
    db.session.flush()

    for city_code, spots in SPOTS.items():
        for (name, lon, lat, category, tags,
             description, rating) in spots:
            db.session.add(Spot(
                name=name, city_id=city_objs[city_code].id,
                category=category, tags=tags, lon=lon, lat=lat,
                description=description, rating=rating,
                wiki_url=WIKI + name,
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
    return True
