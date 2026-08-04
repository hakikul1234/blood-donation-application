from flask import jsonify

def success_response(message, data=None, status_code=200):
    """Return success response"""
    response = {
        'success': True,
        'message': message,
        'data': data
    }
    return jsonify(response), status_code

def error_response(message, status_code=400):
    """Return error response"""
    response = {
        'success': False,
        'message': message,
        'data': None
    }
    return jsonify(response), status_code
