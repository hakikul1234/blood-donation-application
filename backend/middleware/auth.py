from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from functools import wraps
from utils.response import error_response

def token_required(fn):
    """Decorator to require JWT token"""
    @wraps(fn)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            current_user_id = get_jwt_identity()
            return fn(current_user_id, *args, **kwargs)
        except Exception as e:
            return error_response('Unauthorized: ' + str(e), 401)
    return decorated
