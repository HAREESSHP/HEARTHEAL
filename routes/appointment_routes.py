from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from datetime import datetime
from bson import ObjectId

appointment_bp = Blueprint('appointment', __name__)

def init_appointment_routes(appointment_model, doctor_model, user_model):
    
    @appointment_bp.route('/book', methods=['POST'])
    @token_required
    def book_appointment():
        """Book an appointment with a doctor"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        doctor_id = data.get('doctor_id')
        scheduled_time = data.get('scheduled_time')
        notes = data.get('notes')
        
        if not all([doctor_id, scheduled_time]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Verify doctor exists and is verified
        doctor = doctor_model.get_doctor_by_id(doctor_id)
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        if not doctor.get('is_verified', False):
            return jsonify({'error': 'Doctor is not verified'}), 400
        
        # Parse scheduled time
        try:
            scheduled_datetime = datetime.fromisoformat(scheduled_time.replace('Z', '+00:00'))
        except:
            return jsonify({'error': 'Invalid datetime format'}), 400
        
        # Create appointment
        appointment = appointment_model.create_appointment(
            user_id, doctor_id, scheduled_datetime, notes
        )
        
        return jsonify({
            'message': 'Appointment booked successfully',
            'appointment': {
                'id': str(appointment['_id']),
                'doctor_id': str(appointment['doctor_id']),
                'scheduled_time': appointment['scheduled_time'].isoformat(),
                'status': appointment['status']
            }
        }), 201
    
    @appointment_bp.route('/my-appointments', methods=['GET'])
    @token_required
    def get_my_appointments():
        """Get user's appointments"""
        user_id = get_current_user_id()
        appointments = appointment_model.get_user_appointments(user_id)
        
        formatted_appointments = []
        for appointment in appointments:
            doctor = doctor_model.get_doctor_by_id(str(appointment['doctor_id']))
            formatted_appointments.append({
                'id': str(appointment['_id']),
                'doctor_name': doctor['name'] if doctor else 'Unknown',
                'doctor_specialization': doctor['specialization'] if doctor else '',
                'scheduled_time': appointment['scheduled_time'].isoformat(),
                'notes': appointment.get('notes'),
                'status': appointment['status'],
                'created_at': appointment['created_at'].isoformat()
            })
        
        return jsonify({'appointments': formatted_appointments}), 200
    
    @appointment_bp.route('/<appointment_id>', methods=['GET'])
    @token_required
    def get_appointment(appointment_id):
        """Get appointment details"""
        appointment = appointment_model.get_appointment_by_id(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        user_id = get_current_user_id()
        
        # Verify user has access to this appointment
        if str(appointment['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        doctor = doctor_model.get_doctor_by_id(str(appointment['doctor_id']))
        
        return jsonify({
            'appointment': {
                'id': str(appointment['_id']),
                'doctor_name': doctor['name'] if doctor else 'Unknown',
                'doctor_specialization': doctor['specialization'] if doctor else '',
                'scheduled_time': appointment['scheduled_time'].isoformat(),
                'notes': appointment.get('notes'),
                'status': appointment['status'],
                'created_at': appointment['created_at'].isoformat()
            }
        }), 200
    
    @appointment_bp.route('/<appointment_id>/cancel', methods=['PUT'])
    @token_required
    def cancel_appointment(appointment_id):
        """Cancel an appointment"""
        appointment = appointment_model.get_appointment_by_id(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        user_id = get_current_user_id()
        
        # Verify user has access to this appointment
        if str(appointment['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        appointment_model.update_status(appointment_id, 'cancelled')
        
        return jsonify({'message': 'Appointment cancelled successfully'}), 200
    
    return appointment_bp
