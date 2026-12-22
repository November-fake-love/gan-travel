from datetime import datetime
from . import db


class VideoComment(db.Model):
    """短视频评论（扁平列表，按时间排序展示）。"""

    __tablename__ = 'video_comments'

    id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'video_id': self.video_id,
            'author': self.user.username if self.user else '',
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else '',
        }


class VideoFavorite(db.Model):
    """短视频收藏关系（同一用户对同一视频唯一）。"""

    __tablename__ = 'video_favorites'

    id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint('video_id', 'user_id', name='uq_video_user'),
    )
