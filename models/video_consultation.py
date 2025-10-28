from datetime import datetime
from bson import ObjectId

class VideoConsultation:
    def __init__(self, db):
        self.collection = db.video_consultations
        
    def create_consultation(self, appointment_id, user_id, doctor_id):
        """Create a video consultation record"""
        consultation_data = {
            'appointment_id': ObjectId(appointment_id),
            'user_id': ObjectId(user_id),
            'doctor_id': ObjectId(doctor_id),
            'room_id': str(ObjectId()),  # Unique room ID
            'status': 'waiting',  # waiting, in_progress, completed, cancelled
            'started_at': None,
            'ended_at': None,
            'duration_minutes': 0,
            'recording_url': None,
            'notes': None,
            'created_at': datetime.utcnow()
        }
        
        result = self.collection.insert_one(consultation_data)
        consultation_data['_id'] = result.inserted_id
        return consultation_data
    
    def get_consultation_by_id(self, consultation_id):
        """Get consultation by ID"""
        return self.collection.find_one({'_id': ObjectId(consultation_id)})
    
    def get_consultation_by_appointment(self, appointment_id):
        """Get consultation by appointment ID"""
        return self.collection.find_one({'appointment_id': ObjectId(appointment_id)})
    
    def start_consultation(self, consultation_id):
        """Mark consultation as started"""
        self.collection.update_one(
            {'_id': ObjectId(consultation_id)},
            {
                '$set': {
                    'status': 'in_progress',
                    'started_at': datetime.utcnow()
                }
            }
        )
        return True
    
    def end_consultation(self, consultation_id, notes=None):
        """Mark consultation as completed"""
        consultation = self.get_consultation_by_id(consultation_id)
        
        if consultation and consultation.get('started_at'):
            duration = (datetime.utcnow() - consultation['started_at']).total_seconds() / 60
        else:
            duration = 0
        
        update_data = {
            'status': 'completed',
            'ended_at': datetime.utcnow(),
            'duration_minutes': int(duration)
        }
        
        if notes:
            update_data['notes'] = notes
        
        self.collection.update_one(
            {'_id': ObjectId(consultation_id)},
            {'$set': update_data}
        )
        return True
    
    def get_user_consultations(self, user_id):
        """Get all consultations for a user"""
        return list(self.collection.find({
            'user_id': ObjectId(user_id)
        }).sort('created_at', -1))
    
    def get_doctor_consultations(self, doctor_id):
        """Get all consultations for a doctor"""
        return list(self.collection.find({
            'doctor_id': ObjectId(doctor_id)
        }).sort('created_at', -1))
