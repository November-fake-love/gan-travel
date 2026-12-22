from flask import Blueprint, request, jsonify

from services import feed_service

videos_bp = Blueprint('videos', __name__)


@videos_bp.route('/feed', methods=['GET'])
def feed():
    limit = int(request.args.get('limit', 10))
    return jsonify(feed_service.video_feed(limit))


@videos_bp.route('/top', methods=['GET'])
def top():
    k = int(request.args.get('k', 5))
    return jsonify(feed_service.top_liked_videos(k))


@videos_bp.route('/<int:video_id>/like', methods=['POST'])
def like(video_id):
    result = feed_service.like_video(video_id)
    if result is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify(result)


@videos_bp.route('/<int:video_id>/comments', methods=['GET'])
def comments(video_id):
    return jsonify(feed_service.list_comments(video_id))


@videos_bp.route('/<int:video_id>/comments', methods=['POST'])
def add_comment(video_id):
    data = request.get_json(force=True)
    content = (data.get('content') or '').strip()
    if not content:
        return jsonify({'error': '内容不能为空'}), 400
    result = feed_service.add_comment(video_id, content)
    if result is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify(result), 201


@videos_bp.route('/<int:video_id>/favorite', methods=['POST'])
def favorite(video_id):
    result = feed_service.toggle_favorite(video_id)
    if result is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify(result)
