from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .spot import City, Spot
from .review import Review
from .video import Video
from .video_ext import VideoComment, VideoFavorite
from .notification import Notification

__all__ = ['db', 'User', 'City', 'Spot', 'Review', 'Video',
           'VideoComment', 'VideoFavorite', 'Notification']
