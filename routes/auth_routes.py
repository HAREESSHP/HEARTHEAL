from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token
from utils.auth import validate_email, validate_password
from bson import ObjectId

auth_bp = Blueprint('auth', __name__)

def init_auth_routes(user_model, doctor_model):
    
    @auth_bp.route('/register/user', methods=['POST'])
    def register_user():
        """Register a new user"""
        data = request.get_json()
        
        # Validate input
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        anonymous_username = data.get('anonymous_username')
        
        if not all([name, email, password]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        if not validate_email(email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        if not validate_password(password):
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        # Create user
        user, error = user_model.create_user(name, email, password, anonymous_username)
        
        if error:
            return jsonify({'error': error}), 400
        
        # Create tokens
        access_token = create_access_token(
            identity=str(user['_id']),
            additional_claims={'role': 'user'}
        )
        refresh_token = create_refresh_token(identity=str(user['_id']))
        
        return jsonify({
            'message': 'User registered successfully',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'anonymous_username': user['anonymous_username'],
                'role': 'user'
            }
        }), 201
    
    @auth_bp.route('/register/doctor', methods=['POST'])
    def register_doctor():
        """Register a new doctor"""
        data = request.get_json()
        
        # Validate input
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        specialization = data.get('specialization')
        license_number = data.get('license_number')
        
        if not all([name, email, password, specialization, license_number]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        if not validate_email(email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        if not validate_password(password):
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        # Create doctor
        doctor, error = doctor_model.create_doctor(
            name, email, password, specialization, license_number
        )
        
        if error:
            return jsonify({'error': error}), 400
        
        return jsonify({
            'message': 'Doctor registered successfully. Awaiting admin verification.',
            'doctor': {
                'id': str(doctor['_id']),
                'name': doctor['name'],
                'email': doctor['email'],
                'specialization': doctor['specialization'],
                'is_verified': False
            }
        }), 201
    
    @auth_bp.route('/login/user', methods=['POST'])
    def login_user():
        """Login user"""
        data = request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        
        if not all([email, password]):
            return jsonify({'error': 'Missing email or password'}), 400
        
        # Verify credentials
        user = user_model.verify_password(email, password)
        
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Create tokens
        access_token = create_access_token(
            identity=str(user['_id']),
            additional_claims={'role': user['role']}
        )
        refresh_token = create_refresh_token(identity=str(user['_id']))
        
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'anonymous_username': user['anonymous_username'],
                'role': user['role'],
                'healing_progress': user.get('healing_progress', 0)
            }
        }), 200
    
    @auth_bp.route('/login/doctor', methods=['POST'])
    def login_doctor():
        """Login doctor"""
        data = request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        
        if not all([email, password]):
            return jsonify({'error': 'Missing email or password'}), 400
        
        # Verify credentials
        doctor = doctor_model.verify_password(email, password)
        
        if not doctor:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        if not doctor.get('is_verified', False):
            return jsonify({'error': 'Account not yet verified by admin'}), 403
        
        # Create tokens
        access_token = create_access_token(
            identity=str(doctor['_id']),
            additional_claims={'role': 'doctor'}
        )
        refresh_token = create_refresh_token(identity=str(doctor['_id']))
        
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'doctor': {
                'id': str(doctor['_id']),
                'name': doctor['name'],
                'email': doctor['email'],
                'specialization': doctor['specialization'],
                'role': 'doctor',
                'total_consultations': doctor.get('total_consultations', 0)
            }
        }), 200
    
    return auth_bp
