from app import db


class Agent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    codename = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    access_level = db.Column(db.String(50))

    def __repr__(self):
        return f'<Agent {self.codename}>'