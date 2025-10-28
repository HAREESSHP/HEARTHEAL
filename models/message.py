from datetime import datetime
from bson import ObjectId

class Message:
    def __init__(self, db):
        self.collection = db.messages
        
    def send_message(self, sender_id, receiver_id, content, message_type='text'):
        """Send a message"""
        message_data = {
            'sender_id': ObjectId(sender_id),
            'receiver_id': ObjectId(receiver_id),
            'content': content,
            'message_type': message_type,  # text, image, etc.
            'is_read': False,
            'created_at': datetime.utcnow()
        }
        
        result = self.collection.insert_one(message_data)
        message_data['_id'] = result.inserted_id
        return message_data
    
    def get_conversation(self, user1_id, user2_id, limit=50):
        """Get conversation between two users"""
        return list(self.collection.find({
            '$or': [
                {'sender_id': ObjectId(user1_id), 'receiver_id': ObjectId(user2_id)},
                {'sender_id': ObjectId(user2_id), 'receiver_id': ObjectId(user1_id)}
            ]
        }).sort('created_at', -1).limit(limit))
    
    def mark_as_read(self, message_id):
        """Mark message as read"""
        self.collection.update_one(
            {'_id': ObjectId(message_id)},
            {'$set': {'is_read': True}}
        )
        return True
    
    def get_unread_count(self, user_id):
        """Get unread message count for a user"""
        return self.collection.count_documents({
            'receiver_id': ObjectId(user_id),
            'is_read': False
        })
    
    def get_user_conversations(self, user_id):
        """Get all conversations for a user"""
        pipeline = [
            {
                '$match': {
                    '$or': [
                        {'sender_id': ObjectId(user_id)},
                        {'receiver_id': ObjectId(user_id)}
                    ]
                }
            },
            {
                '$sort': {'created_at': -1}
            },
            {
                '$group': {
                    '_id': {
                        '$cond': [
                            {'$eq': ['$sender_id', ObjectId(user_id)]},
                            '$receiver_id',
                            '$sender_id'
                        ]
                    },
                    'last_message': {'$first': '$$ROOT'}
                }
            }
        ]
        
        return list(self.collection.aggregate(pipeline))
