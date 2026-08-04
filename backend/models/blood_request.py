from database.db import db
from datetime import datetime

class BloodRequest(db.Model):
    __tablename__ = 'blood_requests'

    id = db.Column(db.Integer, primary_key=True)
    recipient_id = db.Column(db.Integer, db.ForeignKey('recipients.id'), nullable=False)
    hospital_id = db.Column(db.Integer, db.ForeignKey('hospitals.id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    units = db.Column(db.Float, nullable=False)  # in units/bags
    status = db.Column(db.String(50), default='pending', nullable=False)  # pending, approved, rejected, completed
    urgency = db.Column(db.String(20), default='normal', nullable=False)  # normal, urgent, critical
    reason = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        """Convert blood request to dictionary"""
        return {
            'id': self.id,
            'recipient_id': self.recipient_id,
            'recipient_name': self.recipient.user.name,
            'hospital_id': self.hospital_id,
            'hospital_name': self.hospital_obj.name,
            'blood_group': self.blood_group,
            'units': self.units,
            'status': self.status,
            'urgency': self.urgency,
            'reason': self.reason,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
