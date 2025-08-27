class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Unique identifier
    date = db.Column(db.DateTime, default=datetime.datetime.utcnow)  # Event timestamp
    event = db.Column(db.String(200), nullable=False)  # Event description