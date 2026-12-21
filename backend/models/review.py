from datetime import datetime
from . import db


class Review(db.Model):
    __tablename__ = 'reviews'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    spot_id = db.Column(db.Integer, db.ForeignKey('spots.id'))
    parent_id = db.Column(db.Integer, db.ForeignKey('reviews.id'), nullable=True)
    content = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, default=5)
    likes = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', lazy=True)
    children = db.relationship('Review', backref=db.backref(
        'parent', remote_side=[id]), lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'author': self.user.username if self.user else '',
            'spot_id': self.spot_id,
            'parent_id': self.parent_id,
            'content': self.content,
            'rating': self.rating,
            'likes': self.likes,
            'created_at': self.created_at.isoformat() if self.created_at else '',
        }
