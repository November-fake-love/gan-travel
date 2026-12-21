from datetime import datetime
from . import db


class Video(db.Model):
    __tablename__ = 'videos'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    spot_id = db.Column(db.Integer, db.ForeignKey('spots.id'), nullable=True)
    title = db.Column(db.String(128), nullable=False)
    url = db.Column(db.String(256), nullable=False)
    cover = db.Column(db.String(256), default='')
    likes = db.Column(db.Integer, default=0)
    comments_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', lazy=True)
    spot = db.relationship('Spot', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'url': self.url,
            'cover': self.cover,
            'likes': self.likes,
            'comments_count': self.comments_count,
            'author': self.user.to_dict() if self.user else None,
            'spot': self.spot.name if self.spot else None,
        }
