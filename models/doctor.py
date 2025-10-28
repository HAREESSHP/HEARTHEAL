from datetime import datetime
from bson import ObjectId
import bcrypt

class Doctor:
    def __init__(self, db):
        self.collection = db.doctors
        
    def create_doctor(self, name, email, password, specialization, license_number):
        """Create a new doctor profile"""
        # Check if email already exists
        if self.collection.find_one({'email': email}):
            return None, "Email already exists"
        
        # Hash password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        doctor_data = {
            'name': name,
            'email': email,
            'password': hashed_password,
            'specialization': specialization,
            'license_number': license_number,
            'role': 'doctor',
            'is_verified': False,  # Admin needs to verify
            'is_active': True,
            'created_at': datetime.utcnow(),
            'availability': [],
            'rating': 0,
            'total_consultations': 0
        }
        
        result = self.collection.insert_one(doctor_data)
        doctor_data['_id'] = result.inserted_id
        return doctor_data, None
    
    def verify_password(self, email, password):
        """Verify doctor password"""
        doctor = self.collection.find_one({'email': email})
        if doctor and bcrypt.checkpw(password.encode('utf-8'), doctor['password']):
            return doctor
        return None
    
    def get_doctor_by_id(self, doctor_id):
        """Get doctor by ID"""
        return self.collection.find_one({'_id': ObjectId(doctor_id)})
    
    def verify_doctor(self, doctor_id):
        """Admin verifies doctor"""
        self.collection.update_one(
            {'_id': ObjectId(doctor_id)},
            {'$set': {'is_verified': True}}
        )
        return True
    
    def get_all_doctors(self, verified_only=False):
        """Get all doctors"""
        query = {'is_verified': True} if verified_only else {}
        return list(self.collection.find(query))
    
    def update_availability(self, doctor_id, availability_slots):
        """Update doctor's availability"""
        self.collection.update_one(
            {'_id': ObjectId(doctor_id)},
            {'$set': {'availability': availability_slots}}
        )
        return True
    
    def increment_consultations(self, doctor_id):
        """Increment total consultations"""
        self.collection.update_one(
            {'_id': ObjectId(doctor_id)},
            {'$inc': {'total_consultations': 1}}
        )
        return True
