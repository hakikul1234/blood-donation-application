from models.donor import Donor
from models.blood_request import BloodRequest
from models.donation import Donation
from database.db import db

def get_available_donors(blood_group, city=None):
    """Get available donors by blood group and city"""
    query = Donor.query.filter_by(blood_group=blood_group, availability=True)
    if city:
        query = query.filter_by(city=city)
    return query.all()

def get_compatible_blood_groups(blood_group):
    """Get compatible blood groups for transfusion"""
    # Simplified compatibility
    compatibility_map = {
        'O+': ['O+', 'A+', 'B+', 'AB+'],
        'O-': ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-'],
        'A+': ['A+', 'AB+'],
        'A-': ['A+', 'A-', 'AB+', 'AB-'],
        'B+': ['B+', 'AB+'],
        'B-': ['B+', 'B-', 'AB+', 'AB-'],
        'AB+': ['AB+'],
        'AB-': ['AB+', 'AB-']
    }
    return compatibility_map.get(blood_group, [blood_group])

def calculate_statistics():
    """Calculate system statistics"""
    total_donors = Donor.query.count()
    total_requests = BloodRequest.query.count()
    pending_requests = BloodRequest.query.filter_by(status='pending').count()
    total_donations = Donation.query.count()
    
    return {
        'total_donors': total_donors,
        'total_requests': total_requests,
        'pending_requests': pending_requests,
        'total_donations': total_donations
    }

def update_blood_inventory(hospital_id, blood_group, units, operation='add'):
    """Update blood inventory"""
    from models.blood_inventory import BloodInventory
    
    inventory = BloodInventory.query.filter_by(
        hospital_id=hospital_id,
        blood_group=blood_group
    ).first()
    
    if not inventory:
        inventory = BloodInventory(
            hospital_id=hospital_id,
            blood_group=blood_group,
            units=0
        )
        db.session.add(inventory)
    
    if operation == 'add':
        inventory.units += units
    elif operation == 'subtract':
        inventory.units = max(0, inventory.units - units)
    
    db.session.commit()
    return inventory
