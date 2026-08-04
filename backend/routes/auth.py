from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models.user import User
from database.db import db
from utils.response import success_response, error_response
from utils.validators import validate_email, validate_password, validate_phone
from middleware.auth import token_required

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not data.get('name') or not data.get('email') or not data.get('password'):
            return error_response('Name, email, and password are required', 400)
        
        # Validate email format
        if not validate_email(data['email']):
            return error_response('Invalid email format', 400)
        
        # Validate password strength
        is_valid, message = validate_password(data['password'])
        if not is_valid:
            return error_response(message, 400)
        
        # Check if user already exists
        existing_user = User.query.filter_by(email=data['email']).first()
        if existing_user:
            return error_response('Email already registered', 400)
        
        # Create new user
        user = User(
            name=data['name'],
            email=data['email'],
            phone=data.get('phone'),
            address=data.get('address'),
            role=data.get('role', 'user')
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return success_response('User registered successfully', user.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Registration failed: {str(e)}', 500)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return error_response('Email and password are required', 400)
        
        # Find user by email
        user = User.query.filter_by(email=data['email']).first()
        
        if not user or not user.check_password(data['password']):
            return error_response('Invalid email or password', 401)
        
        # Create JWT token
        access_token = create_access_token(identity=user.id)
        
        return success_response('Login successful', {
            'token': access_token,
            'user': user.to_dict()
        })
    except Exception as e:
        return error_response(f'Login failed: {str(e)}', 500)

@auth_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(current_user_id):
    """Get current user profile"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        return success_response('Profile retrieved', user.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve profile: {str(e)}', 500)

@auth_bp.route('/profile', methods=['PUT'])
@token_required
def update_profile(current_user_id):
    """Update user profile"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        data = request.get_json()
        
        # Update allowed fields
        if 'name' in data:
            user.name = data['name']
        if 'phone' in data:
            user.phone = data['phone']
        if 'address' in data:
            user.address = data['address']
        
        db.session.commit()
        
        return success_response('Profile updated successfully', user.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to update profile: {str(e)}', 500)

@auth_bp.route('/verify-token', methods=['GET'])
@token_required
def verify_token(current_user_id):
    """Verify JWT token"""
    try:
        user = User.query.get(current_user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        return success_response('Token is valid', user.to_dict())
    except Exception as e:
        return error_response(f'Token verification failed: {str(e)}', 401)
