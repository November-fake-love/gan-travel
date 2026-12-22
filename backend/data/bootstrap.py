# -*- coding: utf-8 -*-
"""启动引导：数据库为空时自动导入种子数据，已有数据则跳过，保证部署后免手动建库。"""

from models import db, User, City, Spot, Video, Review
from data.seed_data import (CITIES, SPOTS, VIDEOS, SEED_USERS,
                            REVIEW_SEED)

# 国内可直接访问的百度百科词条链接（维基百科国内打不开）
BAIKE = 'https://baike.baidu.com/item/'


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

    # 演示用户（用户名即中文昵称）
    user_objs = {}
    for username, bio in SEED_USERS:
        u = User(username=username, password_hash='123456', bio=bio)
        db.session.add(u)
        user_objs[username] = u
    db.session.flush()

    # 初始点评：先插根点评，再插楼中楼回复
    for city_code, spot_name, roots in REVIEW_SEED:
        city = city_objs[city_code]
        spot = Spot.query.filter_by(city_id=city.id,
                                    name=spot_name).first()
        if spot is None:
            continue
        for author, content, rating, likes, replies in roots:
            root_review = Review(
                user_id=user_objs[author].id, spot_id=spot.id,
                content=content, rating=rating, likes=likes,
            )
            db.session.add(root_review)
            db.session.flush()
            for reply_author, reply_content in replies:
                db.session.add(Review(
                    user_id=user_objs[reply_author].id,
                    spot_id=spot.id, content=reply_content,
                    parent_id=root_review.id, rating=5, likes=0,
                ))

    db.session.commit()
    return True
