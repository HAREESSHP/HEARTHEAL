from flask import Blueprint, request, jsonify
from utils.auth import token_required, role_required, get_current_user_id
from bson import ObjectId

doctor_bp = Blueprint('doctor', __name__)

def init_doctor_routes(doctor_model, appointment_model, user_model):
    
    @doctor_bp.route('/list', methods=['GET'])
    @token_required
    def get_doctors():
        """Get list of verified doctors"""
        doctors = doctor_model.get_all_doctors(verified_only=True)
        
        formatted_doctors = []
        for doctor in doctors:
            formatted_doctors.append({
                'id': str(doctor['_id']),
                'name': doctor['name'],
                'specialization': doctor['specialization'],
                'rating': doctor.get('rating', 0),
                'total_consultations': doctor.get('total_consultations', 0),
                'availability': doctor.get('availability', [])
            })
        
        return jsonify({'doctors': formatted_doctors}), 200
    
    @doctor_bp.route('/profile', methods=['GET'])
    @role_required('doctor')
    def get_doctor_profile():
        """Get doctor profile"""
        doctor_id = get_current_user_id()
        doctor = doctor_model.get_doctor_by_id(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        return jsonify({
            'doctor': {
                'id': str(doctor['_id']),
                'name': doctor['name'],
                'email': doctor['email'],
                'specialization': doctor['specialization'],
                'license_number': doctor['license_number'],
                'is_verified': doctor.get('is_verified', False),
                'rating': doctor.get('rating', 0),
                'total_consultations': doctor.get('total_consultations', 0),
                'availability': doctor.get('availability', [])
            }
        }), 200
    
    @doctor_bp.route('/availability', methods=['POST'])
    @role_required('doctor')
    def update_availability():
        """Update doctor availability"""
        doctor_id = get_current_user_id()
        data = request.get_json()
        
        availability = data.get('availability', [])
        
        doctor_model.update_availability(doctor_id, availability)
        
        return jsonify({'message': 'Availability updated successfully'}), 200
    
    @doctor_bp.route('/appointments', methods=['GET'])
    @role_required('doctor')
    def get_appointments():
        """Get doctor's appointments"""
        doctor_id = get_current_user_id()
        appointments = appointment_model.get_doctor_appointments(doctor_id)
        
        formatted_appointments = []
        for appointment in appointments:
            user = user_model.get_user_by_id(str(appointment['user_id']))
            formatted_appointments.append({
                'id': str(appointment['_id']),
                'user_name': user['anonymous_username'] if user else 'Unknown',
                'scheduled_time': appointment['scheduled_time'].isoformat(),
                'notes': appointment.get('notes'),
                'status': appointment['status'],
                'created_at': appointment['created_at'].isoformat()
            })
        
        return jsonify({'appointments': formatted_appointments}), 200
    
    @doctor_bp.route('/appointments/<appointment_id>/status', methods=['PUT'])
    @role_required('doctor')
    def update_appointment_status(appointment_id):
        """Update appointment status"""
        data = request.get_json()
        status = data.get('status')
        
        if status not in ['pending', 'confirmed', 'completed', 'cancelled']:
            return jsonify({'error': 'Invalid status'}), 400
        
        appointment_model.update_status(appointment_id, status)
        
        if status == 'completed':
            appointment = appointment_model.get_appointment_by_id(appointment_id)
            if appointment:
                doctor_model.increment_consultations(str(appointment['doctor_id']))
        
        return jsonify({'message': 'Appointment status updated'}), 200
    
    @doctor_bp.route('/dashboard', methods=['GET'])
    @role_required('doctor')
    def get_doctor_dashboard():
        """Get doctor dashboard data"""
        doctor_id = get_current_user_id()
        doctor = doctor_model.get_doctor_by_id(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        # Get upcoming appointments
        upcoming = appointment_model.get_upcoming_appointments(doctor_id)
        
        formatted_upcoming = []
        for appointment in upcoming[:5]:  # Next 5 appointments
            user = user_model.get_user_by_id(str(appointment['user_id']))
            formatted_upcoming.append({
                'id': str(appointment['_id']),
                'user_name': user['anonymous_username'] if user else 'Unknown',
                'scheduled_time': appointment['scheduled_time'].isoformat(),
                'status': appointment['status']
            })
        
        return jsonify({
            'total_consultations': doctor.get('total_consultations', 0),
            'rating': doctor.get('rating', 0),
            'upcoming_appointments': formatted_upcoming,
            'is_verified': doctor.get('is_verified', False)
        }), 200
    
    return doctor_bp
