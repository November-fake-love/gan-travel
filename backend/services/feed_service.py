"""Feed 业务层：视频流、点赞、收藏、评论、通知。"""

from algorithms import top_k, Queue
from models import (Video, VideoComment, VideoFavorite, Notification, db)

# 演示阶段固定当前用户为 demo（id=1）
DEFAULT_USER = 1


def _decorate(video, user_id):
    """附加当前用户收藏态与实时评论数。"""
    item = video.to_dict()
    item['is_favorite'] = VideoFavorite.query.filter_by(
        video_id=video.id, user_id=user_id).first() is not None
    item['comments_count'] = VideoComment.query.filter_by(
        video_id=video.id).count()
    return item


def video_feed(limit=10):
    videos = Video.query.order_by(Video.created_at.desc()).all()
    return [_decorate(v, DEFAULT_USER) for v in videos[:limit]]


def like_video(video_id):
    video = Video.query.get(video_id)
    if video is None:
        return None
    video.likes += 1
    db.session.commit()
    return _decorate(video, DEFAULT_USER)


def top_liked_videos(k=5):
    videos = Video.query.all()
    return [_decorate(v, DEFAULT_USER)
            for v in top_k(videos, k, key=lambda x: x.likes)]


def list_comments(video_id):
    rows = VideoComment.query.filter_by(video_id=video_id).order_by(
        VideoComment.created_at.asc()).all()
    return [r.to_dict() for r in rows]


def add_comment(video_id, content, user_id=DEFAULT_USER):
    video = Video.query.get(video_id)
    if video is None:
        return None
    comment = VideoComment(video_id=video_id, user_id=user_id, content=content)
    db.session.add(comment)
    video.comments_count = (video.comments_count or 0) + 1
    db.session.commit()
    return comment.to_dict()


def toggle_favorite(video_id, user_id=DEFAULT_USER):
    video = Video.query.get(video_id)
    if video is None:
        return None
    existing = VideoFavorite.query.filter_by(
        video_id=video_id, user_id=user_id).first()
    if existing:
        db.session.delete(existing)
        is_favorite = False
    else:
        db.session.add(VideoFavorite(video_id=video_id, user_id=user_id))
        is_favorite = True
    db.session.commit()
    return {'id': video_id, 'is_favorite': is_favorite}


def push_notification(user_id, content, ntype='system', link=''):
    note = Notification(user_id=user_id, content=content,
                        ntype=ntype, link=link)
    db.session.add(note)
    db.session.commit()
    return note.to_dict()


def list_notifications(user_id):
    notes = Notification.query.filter_by(user_id=user_id).order_by(
        Notification.created_at.desc()).all()
    return [n.to_dict() for n in notes]
