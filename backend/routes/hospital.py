from flask import Blueprint, request
from models.user import User
from models.hospital import Hospital
from models.blood_inventory import BloodInventory
from models.blood_request import BloodRequest
from models.donation import Donation
from database.db import db
from utils.response import success_response, error_response
from utils.validators import validate_blood_group, validate_units
from middleware.auth import token_required
from utils.helpers import update_blood_inventory
from datetime import datetime

hospital_bp = Blueprint('hospital', __name__, url_prefix='/api/hospital')

@hospital_bp.route('/register', methods=['POST'])
@token_required
def register_as_hospital(current_user_id):
    """Register user as hospital"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        # Check if already a hospital
        if Hospital.query.filter_by(user_id=current_user_id).first():
            return error_response('User is already a hospital', 400)
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'license_number', 'city', 'state']
        for field in required_fields:
            if field not in data:
                return error_response(f'{field} is required', 400)
        
        # Check if license already exists
        if Hospital.query.filter_by(license_number=data['license_number']).first():
            return error_response('License number already registered', 400)
        
        # Create hospital record
        hospital = Hospital(
            user_id=current_user_id,
            name=data['name'],
            license_number=data['license_number'],
            city=data['city'],
            state=data['state']
        )
        
        user.role = 'hospital'
        db.session.add(hospital)
        db.session.commit()
        
        return success_response('Registered as hospital successfully', hospital.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Registration failed: {str(e)}', 500)

@hospital_bp.route('/profile', methods=['GET'])
@token_required
def get_hospital_profile(current_user_id):
    """Get hospital profile"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        return success_response('Hospital profile retrieved', hospital.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve profile: {str(e)}', 500)

@hospital_bp.route('/profile', methods=['PUT'])
@token_required
def update_hospital_profile(current_user_id):
    """Update hospital profile"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        data = request.get_json()
        
        # Update allowed fields
        if 'name' in data:
            hospital.name = data['name']
        if 'city' in data:
            hospital.city = data['city']
        if 'state' in data:
            hospital.state = data['state']
        
        db.session.commit()
        
        return success_response('Hospital profile updated', hospital.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update profile: {str(e)}', 500)

@hospital_bp.route('/inventory', methods=['GET'])
@token_required
def get_inventory(current_user_id):
    """Get hospital blood inventory"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        inventory = BloodInventory.query.filter_by(hospital_id=hospital.id).all()
        
        return success_response('Blood inventory retrieved', [i.to_dict() for i in inventory])
    except Exception as e:
        return error_response(f'Failed to retrieve inventory: {str(e)}', 500)

@hospital_bp.route('/inventory', methods=['PUT'])
@token_required
def update_inventory(current_user_id):
    """Update blood inventory"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        data = request.get_json()
        
        # Validate required fields
        if 'blood_group' not in data or 'units' not in data:
            return error_response('Blood group and units are required', 400)
        
        # Validate blood group
        if not validate_blood_group(data['blood_group']):
            return error_response('Invalid blood group', 400)
        
        # Validate units
        is_valid, message = validate_units(data['units'])
        if not is_valid:
            return error_response(message, 400)
        
        # Update inventory
        inventory = update_blood_inventory(
            hospital.id,
            data['blood_group'],
            data['units'],
            data.get('operation', 'add')
        )
        
        return success_response('Blood inventory updated', inventory.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update inventory: {str(e)}', 500)

@hospital_bp.route('/requests', methods=['GET'])
@token_required
def get_hospital_requests(current_user_id):
    """Get hospital's blood requests"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        requests = BloodRequest.query.filter_by(hospital_id=hospital.id).all()
        
        return success_response('Blood requests retrieved', [r.to_dict() for r in requests])
    except Exception as e:
        return error_response(f'Failed to retrieve requests: {str(e)}', 500)

@hospital_bp.route('/request/<int:request_id>/approve', methods=['PUT'])
@token_required
def approve_request(current_user_id, request_id):
    """Approve blood request"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        blood_request = BloodRequest.query.get(request_id)
        
        if not blood_request:
            return error_response('Blood request not found', 404)
        
        if blood_request.hospital_id != hospital.id:
            return error_response('Unauthorized', 403)
        
        if blood_request.status != 'pending':
            return error_response('Can only approve pending requests', 400)
        
        blood_request.status = 'approved'
        db.session.commit()
        
        return success_response('Blood request approved', blood_request.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to approve request: {str(e)}', 500)

@hospital_bp.route('/request/<int:request_id>/reject', methods=['PUT'])
@token_required
def reject_request(current_user_id, request_id):
    """Reject blood request"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        blood_request = BloodRequest.query.get(request_id)
        
        if not blood_request:
            return error_response('Blood request not found', 404)
        
        if blood_request.hospital_id != hospital.id:
            return error_response('Unauthorized', 403)
        
        if blood_request.status != 'pending':
            return error_response('Can only reject pending requests', 400)
        
        blood_request.status = 'rejected'
        db.session.commit()
        
        return success_response('Blood request rejected', blood_request.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to reject request: {str(e)}', 500)

@hospital_bp.route('/donation', methods=['POST'])
@token_required
def record_donation(current_user_id):
    """Record a donation"""
    try:
        hospital = Hospital.query.filter_by(user_id=current_user_id).first()
        
        if not hospital:
            return error_response('Hospital profile not found', 404)
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['donor_id', 'blood_group', 'units']
        for field in required_fields:
            if field not in data:
                return error_response(f'{field} is required', 400)
        
        # Validate blood group
        if not validate_blood_group(data['blood_group']):
            return error_response('Invalid blood group', 400)
        
        # Validate units
        is_valid, message = validate_units(data['units'])
        if not is_valid:
            return error_response(message, 400)
        
        # Create donation record
        donation = Donation(
            donor_id=data['donor_id'],
            recipient_id=data.get('recipient_id'),
            hospital_id=hospital.id,
            blood_group=data['blood_group'],
            units=data['units']
        )
        
        # Update blood inventory
        update_blood_inventory(hospital.id, data['blood_group'], data['units'], 'add')
        
        db.session.add(donation)
        db.session.commit()
        
        return success_response('Donation recorded', donation.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to record donation: {str(e)}', 500)

@hospital_bp.route('/<int:hospital_id>', methods=['GET'])
def get_hospital(hospital_id):
    """Get hospital details"""
    try:
        hospital = Hospital.query.get(hospital_id)
        
        if not hospital:
            return error_response('Hospital not found', 404)
        
        return success_response('Hospital retrieved', hospital.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve hospital: {str(e)}', 500)
