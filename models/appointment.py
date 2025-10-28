from datetime import datetime
from bson import ObjectId

class Appointment:
    def __init__(self, db):
        self.collection = db.appointments
        
    def create_appointment(self, user_id, doctor_id, scheduled_time, notes=None):
        """Create a new appointment"""
        appointment_data = {
            'user_id': ObjectId(user_id),
            'doctor_id': ObjectId(doctor_id),
            'scheduled_time': scheduled_time,
            'notes': notes,
            'status': 'pending',  # pending, confirmed, completed, cancelled
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = self.collection.insert_one(appointment_data)
        appointment_data['_id'] = result.inserted_id
        return appointment_data
    
    def get_appointment_by_id(self, appointment_id):
        """Get appointment by ID"""
        return self.collection.find_one({'_id': ObjectId(appointment_id)})
    
    def get_user_appointments(self, user_id):
        """Get all appointments for a user"""
        return list(self.collection.find({'user_id': ObjectId(user_id)}).sort('scheduled_time', -1))
    
    def get_doctor_appointments(self, doctor_id):
        """Get all appointments for a doctor"""
        return list(self.collection.find({'doctor_id': ObjectId(doctor_id)}).sort('scheduled_time', -1))
    
    def update_status(self, appointment_id, status):
        """Update appointment status"""
        self.collection.update_one(
            {'_id': ObjectId(appointment_id)},
            {'$set': {'status': status, 'updated_at': datetime.utcnow()}}
        )
        return True
    
    def get_upcoming_appointments(self, doctor_id):
        """Get upcoming appointments for a doctor"""
        return list(self.collection.find({
            'doctor_id': ObjectId(doctor_id),
            'scheduled_time': {'$gte': datetime.utcnow()},
            'status': {'$in': ['pending', 'confirmed']}
        }).sort('scheduled_time', 1))
