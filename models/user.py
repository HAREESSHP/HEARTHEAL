from datetime import datetime
from bson import ObjectId
import bcrypt

class User:
    def __init__(self, db):
        self.collection = db.users
        
    def create_user(self, name, email, password, anonymous_username=None, role='user'):
        """Create a new user"""
        # Check if email already exists
        if self.collection.find_one({'email': email}):
            return None, "Email already exists"
        
        # Hash password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        user_data = {
            'name': name,
            'email': email,
            'password': hashed_password,
            'anonymous_username': anonymous_username or f"Anonymous_{ObjectId()}",
            'role': role,  # 'user', 'doctor', 'admin'
            'created_at': datetime.utcnow(),
            'mood_history': [],
            'healing_progress': 0,
            'is_active': True
        }
        
        result = self.collection.insert_one(user_data)
        user_data['_id'] = result.inserted_id
        return user_data, None
    
    def verify_password(self, email, password):
        """Verify user password"""
        user = self.collection.find_one({'email': email})
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password']):
            return user
        return None
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        return self.collection.find_one({'_id': ObjectId(user_id)})
    
    def get_user_by_email(self, email):
        """Get user by email"""
        return self.collection.find_one({'email': email})
    
    def update_mood(self, user_id, mood, activity=None):
        """Update user's mood history"""
        mood_entry = {
            'mood': mood,
            'activity': activity,
            'timestamp': datetime.utcnow()
        }
        
        self.collection.update_one(
            {'_id': ObjectId(user_id)},
            {'$push': {'mood_history': mood_entry}}
        )
        return True
    
    def update_healing_progress(self, user_id, progress):
        """Update healing progress (0-100)"""
        self.collection.update_one(
            {'_id': ObjectId(user_id)},
            {'$set': {'healing_progress': progress}}
        )
        return True
    
    def get_all_users(self, role=None):
        """Get all users, optionally filtered by role"""
        query = {'role': role} if role else {}
        return list(self.collection.find(query))
