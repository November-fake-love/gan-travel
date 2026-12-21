from . import db


class City(db.Model):
    __tablename__ = 'cities'

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(64), nullable=False)
    country = db.Column(db.String(64), nullable=False)
    lon = db.Column(db.Float, nullable=False)
    lat = db.Column(db.Float, nullable=False)
    tier = db.Column(db.String(16), default='domestic')

    spots = db.relationship('Spot', backref='city', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'code': self.code,
            'name': self.name,
            'country': self.country,
            'lon': self.lon,
            'lat': self.lat,
            'tier': self.tier,
        }


class Spot(db.Model):
    __tablename__ = 'spots'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'))
    category = db.Column(db.String(32), default='attraction')
    tags = db.Column(db.String(256), default='')
    lon = db.Column(db.Float, nullable=False)
    lat = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, default='')
    wiki_url = db.Column(db.String(256), default='')
    rating = db.Column(db.Float, default=0.0)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'city': self.city.name if self.city else None,
            'city_code': self.city.code if self.city else None,
            'category': self.category,
            'tags': self.tags.split(',') if self.tags else [],
            'lon': self.lon,
            'lat': self.lat,
            'description': self.description,
            'wiki_url': self.wiki_url,
            'rating': self.rating,
        }
