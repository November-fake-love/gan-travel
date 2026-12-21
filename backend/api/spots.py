from flask import Blueprint, request, jsonify

from models import City, Spot
from services import search_service

spots_bp = Blueprint('spots', __name__)


@spots_bp.route('/cities', methods=['GET'])
def list_cities():
    return jsonify([c.to_dict() for c in City.query.all()])


@spots_bp.route('/list', methods=['GET'])
def list_spots():
    city_code = request.args.get('city')
    query = Spot.query
    if city_code:
        city = City.query.filter_by(code=city_code).first()
        if city:
            query = query.filter_by(city_id=city.id)
    return jsonify([s.to_dict() for s in query.all()])


@spots_bp.route('/<int:spot_id>', methods=['GET'])
def spot_detail(spot_id):
    spot = Spot.query.get(spot_id)
    if spot is None:
        return jsonify({'error': 'not found'}), 404
    return jsonify(spot.to_dict())


@spots_bp.route('/suggest', methods=['GET'])
def suggest():
    keyword = request.args.get('q', '')
    return jsonify(search_service.suggest(keyword))


@spots_bp.route('/nearby', methods=['GET'])
def nearby():
    lon = float(request.args.get('lon'))
    lat = float(request.args.get('lat'))
    k = int(request.args.get('k', 5))
    rows = search_service.nearest_spots(lon, lat, k)
    result = []
    for spot_id, dist in rows:
        spot = Spot.query.get(spot_id)
        item = spot.to_dict()
        item['distance_km'] = round(dist, 2)
        result.append(item)
    return jsonify(result)
