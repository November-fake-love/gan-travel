"""Feed 业务层：视频流、点赞排行、通知。"""

from algorithms import top_k, Queue
from models import Video, Notification, db


def video_feed(limit=10):
    videos = Video.query.order_by(Video.created_at.desc()).all()
    return [v.to_dict() for v in videos[:limit]]


def like_video(video_id):
    video = Video.query.get(video_id)
    if video is None:
        return None
    video.likes += 1
    db.session.commit()
    return video.to_dict()


def top_liked_videos(k=5):
    videos = Video.query.all()
    return [v.to_dict() for v in top_k(videos, k, key=lambda x: x.likes)]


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
