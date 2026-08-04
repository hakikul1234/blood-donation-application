from database.db import db
from datetime import datetime

class Hospital(db.Model):
    __tablename__ = 'hospitals'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    name = db.Column(db.String(255), nullable=False)
    license_number = db.Column(db.String(100), unique=True, nullable=False)
    city = db.Column(db.String(120), nullable=False)
    state = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    blood_inventory = db.relationship('BloodInventory', backref='hospital', cascade='all, delete-orphan')
    blood_requests = db.relationship('BloodRequest', backref='hospital_obj', cascade='all, delete-orphan')
    donations = db.relationship('Donation', backref='hospital_obj', cascade='all, delete-orphan')

    def to_dict(self):
        """Convert hospital to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'license_number': self.license_number,
            'email': self.user.email,
            'phone': self.user.phone,
            'city': self.city,
            'state': self.state,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
