from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
import os
import time
import hashlib

video_bp = Blueprint('video', __name__)

def init_video_routes(video_consultation_model, appointment_model):
    
    @video_bp.route('/consultation/create', methods=['POST'])
    @token_required
    def create_consultation():
        """Create video consultation for appointment"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        appointment_id = data.get('appointment_id')
        
        if not appointment_id:
            return jsonify({'error': 'Appointment ID required'}), 400
        
        # Verify appointment exists and belongs to user
        appointment = appointment_model.get_appointment_by_id(appointment_id)
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        if str(appointment['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        # Check if consultation already exists
        existing = video_consultation_model.get_consultation_by_appointment(appointment_id)
        if existing:
            return jsonify({
                'consultation': {
                    'id': str(existing['_id']),
                    'room_id': existing['room_id'],
                    'status': existing['status']
                }
            }), 200
        
        # Create consultation
        consultation = video_consultation_model.create_consultation(
            appointment_id,
            str(appointment['user_id']),
            str(appointment['doctor_id'])
        )
        
        # Generate Agora token (simplified - in production use Agora SDK)
        token = generate_agora_token(consultation['room_id'])
        
        return jsonify({
            'message': 'Video consultation created',
            'consultation': {
                'id': str(consultation['_id']),
                'room_id': consultation['room_id'],
                'token': token,
                'status': consultation['status']
            }
        }), 201
    
    @video_bp.route('/consultation/<consultation_id>/start', methods=['POST'])
    @token_required
    def start_consultation(consultation_id):
        """Start video consultation"""
        video_consultation_model.start_consultation(consultation_id)
        
        return jsonify({'message': 'Consultation started'}), 200
    
    @video_bp.route('/consultation/<consultation_id>/end', methods=['POST'])
    @token_required
    def end_consultation(consultation_id):
        """End video consultation"""
        data = request.get_json()
        notes = data.get('notes')
        
        video_consultation_model.end_consultation(consultation_id, notes)
        
        return jsonify({'message': 'Consultation ended'}), 200
    
    @video_bp.route('/consultation/my-consultations', methods=['GET'])
    @token_required
    def get_my_consultations():
        """Get user's video consultations"""
        user_id = get_current_user_id()
        consultations = video_consultation_model.get_user_consultations(user_id)
        
        formatted = []
        for consultation in consultations:
            formatted.append({
                'id': str(consultation['_id']),
                'room_id': consultation['room_id'],
                'status': consultation['status'],
                'duration_minutes': consultation.get('duration_minutes', 0),
                'created_at': consultation['created_at'].isoformat()
            })
        
        return jsonify({'consultations': formatted}), 200
    
    return video_bp

def generate_agora_token(room_id):
    """Generate simple token for video room (placeholder)"""
    # In production, use Agora Token Builder
    app_id = os.getenv('AGORA_APP_ID', 'demo_app_id')
    timestamp = str(int(time.time()))
    token_string = f"{app_id}:{room_id}:{timestamp}"
    return hashlib.sha256(token_string.encode()).hexdigest()[:32]
