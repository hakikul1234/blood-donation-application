import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format"""
    pattern = r'^\+?1?\d{9,15}$'
    return re.match(pattern, phone) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    return True, "Password is valid"

def validate_age(age):
    """Validate donor age"""
    try:
        age = int(age)
        if age < 18 or age > 65:
            return False, "Age must be between 18 and 65"
        return True, "Age is valid"
    except:
        return False, "Invalid age"

def validate_weight(weight):
    """Validate donor weight"""
    try:
        weight = float(weight)
        if weight < 50:
            return False, "Weight must be at least 50 kg"
        return True, "Weight is valid"
    except:
        return False, "Invalid weight"

def validate_blood_group(blood_group):
    """Validate blood group"""
    valid_groups = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']
    return blood_group in valid_groups

def validate_units(units):
    """Validate blood units"""
    try:
        units = float(units)
        if units <= 0:
            return False, "Units must be greater than 0"
        return True, "Units are valid"
    except:
        return False, "Invalid units"
