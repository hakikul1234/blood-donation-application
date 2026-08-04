from database.db import db
from datetime import datetime

class Donor(db.Model):
    __tablename__ = 'donors'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    blood_group = db.Column(db.String(10), nullable=False)  # O+, O-, A+, A-, B+, B-, AB+, AB-
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)  # Male, Female, Other
    weight = db.Column(db.Float, nullable=False)  # in kg
    city = db.Column(db.String(120), nullable=False)
    state = db.Column(db.String(120), nullable=False)
    last_donation = db.Column(db.DateTime, nullable=True)
    availability = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    donations = db.relationship('Donation', backref='donor', cascade='all, delete-orphan')

    def to_dict(self):
        """Convert donor to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.user.name,
            'email': self.user.email,
            'phone': self.user.phone,
            'blood_group': self.blood_group,
            'age': self.age,
            'gender': self.gender,
            'weight': self.weight,
            'city': self.city,
            'state': self.state,
            'last_donation': self.last_donation.isoformat() if self.last_donation else None,
            'availability': self.availability,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
