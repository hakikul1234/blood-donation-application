from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from functools import wraps
from utils.response import error_response
from models.user import User

def admin_required(fn):
    """Decorator to require admin role"""
    @wraps(fn)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            current_user_id = get_jwt_identity()
            user = User.query.get(current_user_id)
            
            if not user or user.role != 'admin':
                return error_response('Admin access required', 403)
            
            return fn(current_user_id, *args, **kwargs)
        except Exception as e:
            return error_response('Unauthorized: ' + str(e), 401)
    return decorated
