from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from models import db
from api import register_blueprints
from data.bootstrap import ensure_seed_data


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)
    db.init_app(app)
    register_blueprints(app)

    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({'status': 'ok', 'service': 'gan-travel'})

    with app.app_context():
        db.create_all()
        if ensure_seed_data():
            app.logger.info('数据库为空，已自动导入种子数据')
    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
