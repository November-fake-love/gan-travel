from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .spot import City, Spot
from .review import Review
from .video import Video
from .notification import Notification

__all__ = ['db', 'User', 'City', 'Spot', 'Review', 'Video', 'Notification']
