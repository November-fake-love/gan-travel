from flask import Blueprint, request, jsonify

from services import review_service

reviews_bp = Blueprint('reviews', __name__)


@reviews_bp.route('/<int:spot_id>', methods=['GET'])
def list_reviews(spot_id):
    return jsonify(review_service.get_review_tree(spot_id))


@reviews_bp.route('', methods=['POST'])
def create_review():
    data = request.get_json(force=True)
    return jsonify(review_service.add_review(
        user_id=data.get('user_id', 1),
        spot_id=data['spot_id'],
        content=data['content'],
        parent_id=data.get('parent_id'),
        rating=data.get('rating', 5),
    )), 201


@reviews_bp.route('/<int:review_id>/like', methods=['POST'])
def like(review_id):
    result = review_service.like_review(review_id)
    if result is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify(result)


@reviews_bp.route('/<int:review_id>', methods=['DELETE'])
def remove(review_id):
    deleted = review_service.delete_review(review_id)
    if deleted is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify({'deleted': deleted})
