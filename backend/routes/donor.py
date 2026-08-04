from flask import Blueprint, request
from models.user import User
from models.donor import Donor
from models.donation import Donation
from database.db import db
from utils.response import success_response, error_response
from utils.validators import validate_age, validate_weight, validate_blood_group
from middleware.auth import token_required
from datetime import datetime

donor_bp = Blueprint('donor', __name__, url_prefix='/api/donor')

@donor_bp.route('/register', methods=['POST'])
@token_required
def register_as_donor(current_user_id):
    """Register user as donor"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        # Check if already a donor
        if Donor.query.filter_by(user_id=current_user_id).first():
            return error_response('User is already a donor', 400)
        
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['blood_group', 'age', 'gender', 'weight', 'city', 'state']
        for field in required_fields:
            if field not in data:
                return error_response(f'{field} is required', 400)
        
        # Validate blood group
        if not validate_blood_group(data['blood_group']):
            return error_response('Invalid blood group', 400)
        
        # Validate age
        is_valid, message = validate_age(data['age'])
        if not is_valid:
            return error_response(message, 400)
        
        # Validate weight
        is_valid, message = validate_weight(data['weight'])
        if not is_valid:
            return error_response(message, 400)
        
        # Create donor record
        donor = Donor(
            user_id=current_user_id,
            blood_group=data['blood_group'],
            age=data['age'],
            gender=data['gender'],
            weight=data['weight'],
            city=data['city'],
            state=data['state'],
            availability=True
        )
        
        user.role = 'donor'
        db.session.add(donor)
        db.session.commit()
        
        return success_response('Registered as donor successfully', donor.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Registration failed: {str(e)}', 500)

@donor_bp.route('/profile', methods=['GET'])
@token_required
def get_donor_profile(current_user_id):
    """Get donor profile"""
    try:
        donor = Donor.query.filter_by(user_id=current_user_id).first()
        
        if not donor:
            return error_response('Donor profile not found', 404)
        
        return success_response('Donor profile retrieved', donor.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve profile: {str(e)}', 500)

@donor_bp.route('/profile', methods=['PUT'])
@token_required
def update_donor_profile(current_user_id):
    """Update donor profile"""
    try:
        donor = Donor.query.filter_by(user_id=current_user_id).first()
        
        if not donor:
            return error_response('Donor profile not found', 404)
        
        data = request.get_json()
        
        # Update allowed fields
        if 'blood_group' in data:
            if validate_blood_group(data['blood_group']):
                donor.blood_group = data['blood_group']
            else:
                return error_response('Invalid blood group', 400)
        
        if 'age' in data:
            is_valid, message = validate_age(data['age'])
            if is_valid:
                donor.age = data['age']
            else:
                return error_response(message, 400)
        
        if 'weight' in data:
            is_valid, message = validate_weight(data['weight'])
            if is_valid:
                donor.weight = data['weight']
            else:
                return error_response(message, 400)
        
        if 'city' in data:
            donor.city = data['city']
        if 'state' in data:
            donor.state = data['state']
        if 'gender' in data:
            donor.gender = data['gender']
        
        db.session.commit()
        
        return success_response('Donor profile updated', donor.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update profile: {str(e)}', 500)

@donor_bp.route('/availability', methods=['PUT'])
@token_required
def update_availability(current_user_id):
    """Update donor availability"""
    try:
        donor = Donor.query.filter_by(user_id=current_user_id).first()
        
        if not donor:
            return error_response('Donor profile not found', 404)
        
        data = request.get_json()
        
        if 'availability' not in data:
            return error_response('Availability status is required', 400)
        
        donor.availability = data['availability']
        db.session.commit()
        
        status = 'Available' if donor.availability else 'Not Available'
        return success_response(f'Availability updated to {status}', donor.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update availability: {str(e)}', 500)

@donor_bp.route('/donation-history', methods=['GET'])
@token_required
def get_donation_history(current_user_id):
    """Get donor's donation history"""
    try:
        donor = Donor.query.filter_by(user_id=current_user_id).first()
        
        if not donor:
            return error_response('Donor profile not found', 404)
        
        donations = Donation.query.filter_by(donor_id=donor.id).all()
        
        return success_response('Donation history retrieved', [d.to_dict() for d in donations])
    except Exception as e:
        return error_response(f'Failed to retrieve donation history: {str(e)}', 500)

@donor_bp.route('/search', methods=['GET'])
def search_donors():
    """Search donors by blood group and city"""
    try:
        blood_group = request.args.get('blood_group')
        city = request.args.get('city')
        
        query = Donor.query.filter_by(availability=True)
        
        if blood_group:
            if not validate_blood_group(blood_group):
                return error_response('Invalid blood group', 400)
            query = query.filter_by(blood_group=blood_group)
        
        if city:
            query = query.filter_by(city=city)
        
        donors = query.all()
        
        return success_response('Donors found', [d.to_dict() for d in donors])
    except Exception as e:
        return error_response(f'Search failed: {str(e)}', 500)

@donor_bp.route('/<int:donor_id>', methods=['GET'])
def get_donor(donor_id):
    """Get donor details"""
    try:
        donor = Donor.query.get(donor_id)
        
        if not donor:
            return error_response('Donor not found', 404)
        
        return success_response('Donor retrieved', donor.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve donor: {str(e)}', 500)
