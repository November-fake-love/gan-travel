from flask import Blueprint, request, jsonify

from services import route_service

routes_bp = Blueprint('routes', __name__)


@routes_bp.route('/intra', methods=['GET'])
def intra_city():
    """城市内路线: city, start, goal, algorithm(dijkstra|astar|floyd)"""
    city = request.args.get('city')
    start = request.args.get('start')
    goal = request.args.get('goal')
    algorithm = request.args.get('algorithm', 'dijkstra')
    return jsonify(route_service.plan_intra(city, start, goal, algorithm))


@routes_bp.route('/intercity', methods=['GET'])
def inter_city():
    """跨城枢纽路线: start, goal"""
    start = request.args.get('start')
    goal = request.args.get('goal')
    return jsonify(route_service.plan_intercity(start, goal))
