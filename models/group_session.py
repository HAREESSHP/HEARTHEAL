from datetime import datetime
from bson import ObjectId

class GroupSession:
    def __init__(self, db):
        self.collection = db.group_sessions
        self.participants = db.session_participants
        
    def create_session(self, doctor_id, title, description, scheduled_time, max_participants=10, topic=None):
        """Create a group therapy session"""
        session_data = {
            'doctor_id': ObjectId(doctor_id),
            'title': title,
            'description': description,
            'topic': topic,
            'scheduled_time': scheduled_time,
            'duration_minutes': 60,  # Default 1 hour
            'max_participants': max_participants,
            'current_participants': 0,
            'status': 'scheduled',  # scheduled, in_progress, completed, cancelled
            'video_room_id': None,  # Will be generated when session starts
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = self.collection.insert_one(session_data)
        session_data['_id'] = result.inserted_id
        return session_data
    
    def get_session_by_id(self, session_id):
        """Get session by ID"""
        return self.collection.find_one({'_id': ObjectId(session_id)})
    
    def get_upcoming_sessions(self, limit=20):
        """Get upcoming group sessions"""
        return list(self.collection.find({
            'scheduled_time': {'$gte': datetime.utcnow()},
            'status': 'scheduled'
        }).sort('scheduled_time', 1).limit(limit))
    
    def get_doctor_sessions(self, doctor_id):
        """Get all sessions for a doctor"""
        return list(self.collection.find({
            'doctor_id': ObjectId(doctor_id)
        }).sort('scheduled_time', -1))
    
    def join_session(self, session_id, user_id):
        """User joins a group session"""
        session = self.get_session_by_id(session_id)
        
        if not session:
            return None, "Session not found"
        
        if session['current_participants'] >= session['max_participants']:
            return None, "Session is full"
        
        # Check if already joined
        existing = self.participants.find_one({
            'session_id': ObjectId(session_id),
            'user_id': ObjectId(user_id)
        })
        
        if existing:
            return None, "Already joined this session"
        
        # Add participant
        participant_data = {
            'session_id': ObjectId(session_id),
            'user_id': ObjectId(user_id),
            'joined_at': datetime.utcnow(),
            'status': 'registered'  # registered, attended, missed
        }
        
        result = self.participants.insert_one(participant_data)
        
        # Update participant count
        self.collection.update_one(
            {'_id': ObjectId(session_id)},
            {
                '$inc': {'current_participants': 1},
                '$set': {'updated_at': datetime.utcnow()}
            }
        )
        
        participant_data['_id'] = result.inserted_id
        return participant_data, None
    
    def leave_session(self, session_id, user_id):
        """User leaves a group session"""
        result = self.participants.delete_one({
            'session_id': ObjectId(session_id),
            'user_id': ObjectId(user_id)
        })
        
        if result.deleted_count > 0:
            # Update participant count
            self.collection.update_one(
                {'_id': ObjectId(session_id)},
                {
                    '$inc': {'current_participants': -1},
                    '$set': {'updated_at': datetime.utcnow()}
                }
            )
            return True
        return False
    
    def get_session_participants(self, session_id):
        """Get all participants of a session"""
        return list(self.participants.find({
            'session_id': ObjectId(session_id)
        }))
    
    def get_user_sessions(self, user_id):
        """Get all sessions user has joined"""
        participant_records = list(self.participants.find({
            'user_id': ObjectId(user_id)
        }))
        
        session_ids = [p['session_id'] for p in participant_records]
        sessions = list(self.collection.find({
            '_id': {'$in': session_ids}
        }).sort('scheduled_time', -1))
        
        return sessions
    
    def update_session_status(self, session_id, status, video_room_id=None):
        """Update session status"""
        update_data = {
            'status': status,
            'updated_at': datetime.utcnow()
        }
        
        if video_room_id:
            update_data['video_room_id'] = video_room_id
        
        self.collection.update_one(
            {'_id': ObjectId(session_id)},
            {'$set': update_data}
        )
        return True
    
    def mark_attendance(self, session_id, user_id, attended=True):
        """Mark user attendance for a session"""
        status = 'attended' if attended else 'missed'
        
        self.participants.update_one(
            {
                'session_id': ObjectId(session_id),
                'user_id': ObjectId(user_id)
            },
            {'$set': {'status': status}}
        )
        return True
