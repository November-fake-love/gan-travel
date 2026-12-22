"""评论业务层：用 CommentTree 组装楼中楼结构。"""

from algorithms import CommentTree
from models import Review, db


def get_review_tree(spot_id):
    tree = CommentTree()
    reviews = Review.query.filter_by(spot_id=spot_id).order_by(
        Review.created_at.asc()).all()
    for review in reviews:
        tree.add_comment(
            review.id, review.user.username if review.user else '',
            review.content, parent_id=review.parent_id,
            ts=review.created_at, rating=review.rating,
            likes=review.likes,
        )
    return [node.to_dict() for node in tree.roots]


def add_review(user_id, spot_id, content, parent_id=None, rating=5):
    review = Review(user_id=user_id, spot_id=spot_id, content=content,
                    parent_id=parent_id, rating=rating)
    db.session.add(review)
    db.session.commit()
    return review.to_dict()


def like_review(review_id):
    review = Review.query.get(review_id)
    if review is None:
        return None
    review.likes += 1
    db.session.commit()
    return review.to_dict()


def delete_review(review_id):
    """删除点评及其全部楼中楼回复，返回删除条数；点评不存在返回 None。"""
    review = Review.query.get(review_id)
    if review is None:
        return None

    # 建立父→子映射，递归收集该节点及所有后代
    children_map = {}
    for r in Review.query.all():
        children_map.setdefault(r.parent_id, []).append(r.id)

    to_delete = []
    stack = [review_id]
    while stack:
        cur = stack.pop()
        to_delete.append(cur)
        stack.extend(children_map.get(cur, []))

    Review.query.filter(Review.id.in_(to_delete)).delete(
        synchronize_session=False)
    db.session.commit()
    return len(to_delete)
