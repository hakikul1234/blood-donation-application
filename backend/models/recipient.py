from database.db import db
from datetime import datetime

class Recipient(db.Model):
    __tablename__ = 'recipients'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    blood_group = db.Column(db.String(10), nullable=False)
    city = db.Column(db.String(120), nullable=False)
    state = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    blood_requests = db.relationship('BloodRequest', backref='recipient', cascade='all, delete-orphan')
    donations = db.relationship('Donation', backref='recipient', cascade='all, delete-orphan')

    def to_dict(self):
        """Convert recipient to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.user.name,
            'email': self.user.email,
            'phone': self.user.phone,
            'blood_group': self.blood_group,
            'city': self.city,
            'state': self.state,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
