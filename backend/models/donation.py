from database.db import db
from datetime import datetime

class Donation(db.Model):
    __tablename__ = 'donations'

    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donors.id'), nullable=False)
    recipient_id = db.Column(db.Integer, db.ForeignKey('recipients.id'), nullable=True)
    hospital_id = db.Column(db.Integer, db.ForeignKey('hospitals.id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    units = db.Column(db.Float, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """Convert donation to dictionary"""
        return {
            'id': self.id,
            'donor_id': self.donor_id,
            'donor_name': self.donor.user.name,
            'recipient_id': self.recipient_id,
            'recipient_name': self.recipient.user.name if self.recipient else 'Unknown',
            'hospital_id': self.hospital_id,
            'hospital_name': self.hospital_obj.name,
            'blood_group': self.blood_group,
            'units': self.units,
            'date': self.date.isoformat() if self.date else None
        }
