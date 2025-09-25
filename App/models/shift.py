# App/models/shift.py
from App.database import db
from datetime import datetime

class Shift(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)  # FK -> user.id
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    clock_in = db.Column(db.DateTime, nullable=True)
    clock_out = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", back_populates="shifts")

    def __init__(self, user_id, start_time, end_time):
        self.user_id = user_id
        self.start_time = start_time
        self.end_time = end_time

    def clock_in_shift(self, ts=None):
        """Record clock in time (ts: datetime or None -> now)."""
        self.clock_in = ts or datetime.utcnow()

    def clock_out_shift(self, ts=None):
        """Record clock out time (ts: datetime or None -> now)."""
        self.clock_out = ts or datetime.utcnow()

    def get_json(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "clock_in": self.clock_in.isoformat() if self.clock_in else None,
            "clock_out": self.clock_out.isoformat() if self.clock_out else None
        }
