from .auth import auth_bp
from .spots import spots_bp
from .routes import routes_bp
from .reviews import reviews_bp
from .videos import videos_bp


def register_blueprints(app):
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(spots_bp, url_prefix='/api/spots')
    app.register_blueprint(routes_bp, url_prefix='/api/routes')
    app.register_blueprint(reviews_bp, url_prefix='/api/reviews')
    app.register_blueprint(videos_bp, url_prefix='/api/videos')
