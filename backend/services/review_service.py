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
            ts=review.created_at,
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
