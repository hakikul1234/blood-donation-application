from database.db import db
from datetime import datetime

class BloodInventory(db.Model):
    __tablename__ = 'blood_inventory'

    id = db.Column(db.Integer, primary_key=True)
    hospital_id = db.Column(db.Integer, db.ForeignKey('hospitals.id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    units = db.Column(db.Float, default=0)  # available units
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Unique constraint on hospital and blood group combination
    __table_args__ = (db.UniqueConstraint('hospital_id', 'blood_group', name='uq_hospital_blood_group'),)

    def to_dict(self):
        """Convert blood inventory to dictionary"""
        return {
            'id': self.id,
            'hospital_id': self.hospital_id,
            'hospital_name': self.hospital.name,
            'blood_group': self.blood_group,
            'units': self.units,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
