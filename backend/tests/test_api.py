def test_health(client):
    resp = client.get('/api/health')
    assert resp.status_code == 200
    assert resp.get_json()['status'] == 'ok'


def test_cities(client):
    resp = client.get('/api/spots/cities')
    assert resp.status_code == 200
    assert len(resp.get_json()) == 11


def test_intra_route(client):
    resp = client.get(
        '/api/routes/intra?city=nanchang&start=滕王阁&goal=八一广场')
    body = resp.get_json()
    assert resp.status_code == 200
    assert body['path'][0] == '滕王阁'
    assert body['path'][-1] == '八一广场'


def test_create_review(client):
    resp = client.post('/api/reviews',
                       json={'spot_id': 1, 'content': '不错', 'rating': 5})
    assert resp.status_code == 201
