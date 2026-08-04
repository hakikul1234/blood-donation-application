from flask import Blueprint, request
from models.user import User
from models.recipient import Recipient
from models.blood_request import BloodRequest
from database.db import db
from utils.response import success_response, error_response
from utils.validators import validate_blood_group, validate_units
from middleware.auth import token_required
from datetime import datetime

recipient_bp = Blueprint('recipient', __name__, url_prefix='/api/recipient')

@recipient_bp.route('/register', methods=['POST'])
@token_required
def register_as_recipient(current_user_id):
    """Register user as recipient"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        # Check if already a recipient
        if Recipient.query.filter_by(user_id=current_user_id).first():
            return error_response('User is already a recipient', 400)
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['blood_group', 'city', 'state']
        for field in required_fields:
            if field not in data:
                return error_response(f'{field} is required', 400)
        
        # Validate blood group
        if not validate_blood_group(data['blood_group']):
            return error_response('Invalid blood group', 400)
        
        # Create recipient record
        recipient = Recipient(
            user_id=current_user_id,
            blood_group=data['blood_group'],
            city=data['city'],
            state=data['state']
        )
        
        user.role = 'recipient'
        db.session.add(recipient)
        db.session.commit()
        
        return success_response('Registered as recipient successfully', recipient.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Registration failed: {str(e)}', 500)

@recipient_bp.route('/profile', methods=['GET'])
@token_required
def get_recipient_profile(current_user_id):
    """Get recipient profile"""
    try:
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        
        if not recipient:
            return error_response('Recipient profile not found', 404)
        
        return success_response('Recipient profile retrieved', recipient.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve profile: {str(e)}', 500)

@recipient_bp.route('/profile', methods=['PUT'])
@token_required
def update_recipient_profile(current_user_id):
    """Update recipient profile"""
    try:
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        
        if not recipient:
            return error_response('Recipient profile not found', 404)
        
        data = request.get_json()
        
        # Update allowed fields
        if 'blood_group' in data:
            if validate_blood_group(data['blood_group']):
                recipient.blood_group = data['blood_group']
            else:
                return error_response('Invalid blood group', 400)
        
        if 'city' in data:
            recipient.city = data['city']
        if 'state' in data:
            recipient.state = data['state']
        
        db.session.commit()
        
        return success_response('Recipient profile updated', recipient.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update profile: {str(e)}', 500)

@recipient_bp.route('/request-blood', methods=['POST'])
@token_required
def request_blood(current_user_id):
    """Create blood request"""
    try:
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        
        if not recipient:
            return error_response('Recipient profile not found', 404)
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['hospital_id', 'blood_group', 'units']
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
        
        # Create blood request
        blood_request = BloodRequest(
            recipient_id=recipient.id,
            hospital_id=data['hospital_id'],
            blood_group=data['blood_group'],
            units=data['units'],
            urgency=data.get('urgency', 'normal'),
            reason=data.get('reason')
        )
        
        db.session.add(blood_request)
        db.session.commit()
        
        return success_response('Blood request created', blood_request.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to create blood request: {str(e)}', 500)

@recipient_bp.route('/requests', methods=['GET'])
@token_required
def get_recipient_requests(current_user_id):
    """Get recipient's blood requests"""
    try:
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        
        if not recipient:
            return error_response('Recipient profile not found', 404)
        
        requests = BloodRequest.query.filter_by(recipient_id=recipient.id).all()
        
        return success_response('Blood requests retrieved', [r.to_dict() for r in requests])
    except Exception as e:
        return error_response(f'Failed to retrieve requests: {str(e)}', 500)

@recipient_bp.route('/request/<int:request_id>', methods=['GET'])
@token_required
def get_request_details(current_user_id, request_id):
    """Get blood request details"""
    try:
        blood_request = BloodRequest.query.get(request_id)
        
        if not blood_request:
            return error_response('Blood request not found', 404)
        
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        if blood_request.recipient_id != recipient.id:
            return error_response('Unauthorized', 403)
        
        return success_response('Blood request retrieved', blood_request.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve request: {str(e)}', 500)

@recipient_bp.route('/request/<int:request_id>', methods=['DELETE'])
@token_required
def cancel_request(current_user_id, request_id):
    """Cancel blood request"""
    try:
        blood_request = BloodRequest.query.get(request_id)
        
        if not blood_request:
            return error_response('Blood request not found', 404)
        
        recipient = Recipient.query.filter_by(user_id=current_user_id).first()
        if blood_request.recipient_id != recipient.id:
            return error_response('Unauthorized', 403)
        
        if blood_request.status != 'pending':
            return error_response('Can only cancel pending requests', 400)
        
        db.session.delete(blood_request)
        db.session.commit()
        
        return success_response('Blood request cancelled')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to cancel request: {str(e)}', 500)
