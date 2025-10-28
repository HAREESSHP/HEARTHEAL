from flask import Blueprint, request, jsonify
from utils.auth import token_required, role_required, get_current_user_id
from datetime import datetime
from bson import ObjectId

group_session_bp = Blueprint('group_session', __name__)

def init_group_session_routes(group_session_model, doctor_model, user_model, achievement_model):
    
    @group_session_bp.route('/upcoming', methods=['GET'])
    @token_required
    def get_upcoming_sessions():
        """Get upcoming group therapy sessions"""
        sessions = group_session_model.get_upcoming_sessions()
        
        formatted = []
        for session in sessions:
            doctor = doctor_model.get_doctor_by_id(str(session['doctor_id']))
            formatted.append({
                'id': str(session['_id']),
                'title': session['title'],
                'description': session['description'],
                'topic': session.get('topic'),
                'doctor_name': doctor['name'] if doctor else 'Unknown',
                'doctor_specialization': doctor['specialization'] if doctor else '',
                'scheduled_time': session['scheduled_time'].isoformat(),
                'duration_minutes': session['duration_minutes'],
                'max_participants': session['max_participants'],
                'current_participants': session['current_participants'],
                'spots_available': session['max_participants'] - session['current_participants'],
                'status': session['status']
            })
        
        return jsonify({'sessions': formatted}), 200
    
    @group_session_bp.route('/create', methods=['POST'])
    @role_required('doctor')
    def create_session():
        """Doctor creates a group session"""
        doctor_id = get_current_user_id()
        data = request.get_json()
        
        title = data.get('title')
        description = data.get('description')
        scheduled_time = data.get('scheduled_time')
        max_participants = data.get('max_participants', 10)
        topic = data.get('topic')
        
        if not all([title, description, scheduled_time]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        try:
            scheduled_datetime = datetime.fromisoformat(scheduled_time.replace('Z', '+00:00'))
        except:
            return jsonify({'error': 'Invalid datetime format'}), 400
        
        session = group_session_model.create_session(
            doctor_id, title, description, scheduled_datetime, max_participants, topic
        )
        
        return jsonify({
            'message': 'Group session created successfully',
            'session': {
                'id': str(session['_id']),
                'title': session['title'],
                'scheduled_time': session['scheduled_time'].isoformat()
            }
        }), 201
    
    @group_session_bp.route('/<session_id>/join', methods=['POST'])
    @token_required
    def join_session(session_id):
        """User joins a group session"""
        user_id = get_current_user_id()
        
        participant, error = group_session_model.join_session(session_id, user_id)
        
        if error:
            return jsonify({'error': error}), 400
        
        # Award achievement for first group session
        user_sessions = group_session_model.get_user_sessions(user_id)
        if len(user_sessions) == 1:
            achievement_model.check_and_award_achievements(user_id, 'first_group_session')
        
        return jsonify({
            'message': 'Successfully joined the session',
            'participant_id': str(participant['_id'])
        }), 200
    
    @group_session_bp.route('/<session_id>/leave', methods=['POST'])
    @token_required
    def leave_session(session_id):
        """User leaves a group session"""
        user_id = get_current_user_id()
        
        success = group_session_model.leave_session(session_id, user_id)
        
        if not success:
            return jsonify({'error': 'Not registered for this session'}), 400
        
        return jsonify({'message': 'Successfully left the session'}), 200
    
    @group_session_bp.route('/my-sessions', methods=['GET'])
    @token_required
    def get_my_sessions():
        """Get user's registered sessions"""
        user_id = get_current_user_id()
        sessions = group_session_model.get_user_sessions(user_id)
        
        formatted = []
        for session in sessions:
            doctor = doctor_model.get_doctor_by_id(str(session['doctor_id']))
            formatted.append({
                'id': str(session['_id']),
                'title': session['title'],
                'description': session['description'],
                'doctor_name': doctor['name'] if doctor else 'Unknown',
                'scheduled_time': session['scheduled_time'].isoformat(),
                'status': session['status'],
                'video_room_id': session.get('video_room_id')
            })
        
        return jsonify({'sessions': formatted}), 200
    
    @group_session_bp.route('/doctor/sessions', methods=['GET'])
    @role_required('doctor')
    def get_doctor_sessions():
        """Get doctor's group sessions"""
        doctor_id = get_current_user_id()
        sessions = group_session_model.get_doctor_sessions(doctor_id)
        
        formatted = []
        for session in sessions:
            participants = group_session_model.get_session_participants(str(session['_id']))
            formatted.append({
                'id': str(session['_id']),
                'title': session['title'],
                'scheduled_time': session['scheduled_time'].isoformat(),
                'participants_count': len(participants),
                'max_participants': session['max_participants'],
                'status': session['status']
            })
        
        return jsonify({'sessions': formatted}), 200
    
    return group_session_bp
