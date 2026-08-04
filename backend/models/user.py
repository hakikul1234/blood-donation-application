from database.db import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(15), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    role = db.Column(db.String(50), default='user', nullable=False)  # admin, donor, recipient, hospital
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    donor = db.relationship('Donor', backref='user', uselist=False, cascade='all, delete-orphan')
    recipient = db.relationship('Recipient', backref='user', uselist=False, cascade='all, delete-orphan')
    hospital = db.relationship('Hospital', backref='user', uselist=False, cascade='all, delete-orphan')

    def set_password(self, password):
        """Hash and set password"""
        self.password = generate_password_hash(password)

    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password, password)

    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
