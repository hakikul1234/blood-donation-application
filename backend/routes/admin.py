from flask import Blueprint, request
from models.user import User
from models.donor import Donor
from models.recipient import Recipient
from models.hospital import Hospital
from models.blood_request import BloodRequest
from models.donation import Donation
from models.blood_inventory import BloodInventory
from database.db import db
from utils.response import success_response, error_response
from middleware.admin_required import admin_required
from utils.helpers import calculate_statistics

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@admin_bp.route('/dashboard', methods=['GET'])
@admin_required
def get_dashboard(current_user_id):
    """Get admin dashboard statistics"""
    try:
        stats = calculate_statistics()
        
        # Additional stats
        total_users = User.query.count()
        total_hospitals = Hospital.query.count()
        total_blood_units = db.session.query(db.func.sum(BloodInventory.units)).scalar() or 0
        
        return success_response('Dashboard retrieved', {
            'total_users': total_users,
            'total_donors': stats['total_donors'],
            'total_recipients': Recipient.query.count(),
            'total_hospitals': total_hospitals,
            'total_requests': stats['total_requests'],
            'pending_requests': stats['pending_requests'],
            'total_donations': stats['total_donations'],
            'total_blood_units': float(total_blood_units)
        })
    except Exception as e:
        return error_response(f'Failed to retrieve dashboard: {str(e)}', 500)

@admin_bp.route('/users', methods=['GET'])
@admin_required
def get_all_users(current_user_id):
    """Get all users"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        role = request.args.get('role')
        
        query = User.query
        
        if role:
            query = query.filter_by(role=role)
        
        users = query.paginate(page=page, per_page=per_page)
        
        return success_response('Users retrieved', {
            'total': users.total,
            'pages': users.pages,
            'current_page': page,
            'per_page': per_page,
            'data': [u.to_dict() for u in users.items]
        })
    except Exception as e:
        return error_response(f'Failed to retrieve users: {str(e)}', 500)

@admin_bp.route('/users/<int:user_id>', methods=['GET'])
@admin_required
def get_user(current_user_id, user_id):
    """Get user details"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        return success_response('User retrieved', user.to_dict())
    except Exception as e:
        return error_response(f'Failed to retrieve user: {str(e)}', 500)

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@admin_required
def delete_user(current_user_id, user_id):
    """Delete user"""
    try:
        if user_id == current_user_id:
            return error_response('Cannot delete your own account', 400)
        
        user = User.query.get(user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        db.session.delete(user)
        db.session.commit()
        
        return success_response('User deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to delete user: {str(e)}', 500)

@admin_bp.route('/donors', methods=['GET'])
@admin_required
def get_all_donors(current_user_id):
    """Get all donors"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        blood_group = request.args.get('blood_group')
        availability = request.args.get('availability')
        
        query = Donor.query
        
        if blood_group:
            query = query.filter_by(blood_group=blood_group)
        
        if availability is not None:
            query = query.filter_by(availability=availability.lower() == 'true')
        
        donors = query.paginate(page=page, per_page=per_page)
        
        return success_response('Donors retrieved', {
            'total': donors.total,
            'pages': donors.pages,
            'current_page': page,
            'per_page': per_page,
            'data': [d.to_dict() for d in donors.items]
        })
    except Exception as e:
        return error_response(f'Failed to retrieve donors: {str(e)}', 500)

@admin_bp.route('/hospitals', methods=['GET'])
@admin_required
def get_all_hospitals(current_user_id):
    """Get all hospitals"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        hospitals = Hospital.query.paginate(page=page, per_page=per_page)
        
        return success_response('Hospitals retrieved', {
            'total': hospitals.total,
            'pages': hospitals.pages,
            'current_page': page,
            'per_page': per_page,
            'data': [h.to_dict() for h in hospitals.items]
        })
    except Exception as e:
        return error_response(f'Failed to retrieve hospitals: {str(e)}', 500)

@admin_bp.route('/blood-requests', methods=['GET'])
@admin_required
def get_all_requests(current_user_id):
    """Get all blood requests"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        status = request.args.get('status')
        
        query = BloodRequest.query
        
        if status:
            query = query.filter_by(status=status)
        
        requests = query.paginate(page=page, per_page=per_page)
        
        return success_response('Blood requests retrieved', {
            'total': requests.total,
            'pages': requests.pages,
            'current_page': page,
            'per_page': per_page,
            'data': [r.to_dict() for r in requests.items]
        })
    except Exception as e:
        return error_response(f'Failed to retrieve requests: {str(e)}', 500)

@admin_bp.route('/blood-requests/<int:request_id>', methods=['DELETE'])
@admin_required
def delete_request(current_user_id, request_id):
    """Delete blood request"""
    try:
        blood_request = BloodRequest.query.get(request_id)
        
        if not blood_request:
            return error_response('Blood request not found', 404)
        
        db.session.delete(blood_request)
        db.session.commit()
        
        return success_response('Blood request deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Failed to delete request: {str(e)}', 500)

@admin_bp.route('/inventory', methods=['GET'])
@admin_required
def get_inventory(current_user_id):
    """Get all blood inventory"""
    try:
        hospital_id = request.args.get('hospital_id', type=int)
        
        query = BloodInventory.query
        
        if hospital_id:
            query = query.filter_by(hospital_id=hospital_id)
        
        inventory = query.all()
        
        return success_response('Blood inventory retrieved', [i.to_dict() for i in inventory])
    except Exception as e:
        return error_response(f'Failed to retrieve inventory: {str(e)}', 500)

@admin_bp.route('/donations', methods=['GET'])
@admin_required
def get_donations(current_user_id):
    """Get all donations"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        donations = Donation.query.paginate(page=page, per_page=per_page)
        
        return success_response('Donations retrieved', {
            'total': donations.total,
            'pages': donations.pages,
            'current_page': page,
            'per_page': per_page,
            'data': [d.to_dict() for d in donations.items]
        })
    except Exception as e:
        return error_response(f'Failed to retrieve donations: {str(e)}', 500)

@admin_bp.route('/reports', methods=['GET'])
@admin_required
def get_reports(current_user_id):
    """Get system reports"""
    try:
        stats = calculate_statistics()
        
        # Blood group availability
        blood_group_stats = db.session.query(
            BloodInventory.blood_group,
            db.func.sum(BloodInventory.units).label('total_units')
        ).group_by(BloodInventory.blood_group).all()
        
        blood_groups = {
            'blood_group': [bg.blood_group for bg in blood_group_stats],
            'units': [float(bg.total_units or 0) for bg in blood_group_stats]
        }
        
        # Request status distribution
        request_status = db.session.query(
            BloodRequest.status,
            db.func.count(BloodRequest.id).label('count')
        ).group_by(BloodRequest.status).all()
        
        status_dist = {
            'status': [rs.status for rs in request_status],
            'count': [rs.count for rs in request_status]
        }
        
        return success_response('Reports retrieved', {
            'statistics': stats,
            'blood_group_availability': blood_groups,
            'request_status_distribution': status_dist
        })
    except Exception as e:
        return error_response(f'Failed to retrieve reports: {str(e)}', 500)
