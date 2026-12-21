from flask import Blueprint, request, jsonify

from models import db, User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json(force=True)
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': '用户名已存在'}), 400
    user = User(username=data['username'],
                password_hash=data.get('password', ''))
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(force=True)
    user = User.query.filter_by(username=data.get('username')).first()
    if user is None or user.password_hash != data.get('password'):
        return jsonify({'error': '用户名或密码错误'}), 401
    return jsonify(user.to_dict())
