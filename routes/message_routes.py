from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from bson import ObjectId

message_bp = Blueprint('message', __name__)

def init_message_routes(message_model, user_model, doctor_model):
    
    @message_bp.route('/send', methods=['POST'])
    @token_required
    def send_message():
        """Send a message"""
        sender_id = get_current_user_id()
        data = request.get_json()
        
        receiver_id = data.get('receiver_id')
        content = data.get('content')
        message_type = data.get('message_type', 'text')
        
        if not all([receiver_id, content]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        message = message_model.send_message(sender_id, receiver_id, content, message_type)
        
        return jsonify({
            'message': 'Message sent successfully',
            'message_data': {
                'id': str(message['_id']),
                'sender_id': str(message['sender_id']),
                'receiver_id': str(message['receiver_id']),
                'content': message['content'],
                'created_at': message['created_at'].isoformat()
            }
        }), 201
    
    @message_bp.route('/conversation/<other_user_id>', methods=['GET'])
    @token_required
    def get_conversation(other_user_id):
        """Get conversation with another user"""
        user_id = get_current_user_id()
        limit = int(request.args.get('limit', 50))
        
        messages = message_model.get_conversation(user_id, other_user_id, limit)
        
        formatted_messages = []
        for msg in reversed(messages):  # Reverse to show oldest first
            formatted_messages.append({
                'id': str(msg['_id']),
                'sender_id': str(msg['sender_id']),
                'receiver_id': str(msg['receiver_id']),
                'content': msg['content'],
                'message_type': msg['message_type'],
                'is_read': msg['is_read'],
                'created_at': msg['created_at'].isoformat()
            })
        
        return jsonify({'messages': formatted_messages}), 200
    
    @message_bp.route('/<message_id>/read', methods=['PUT'])
    @token_required
    def mark_message_read(message_id):
        """Mark message as read"""
        message_model.mark_as_read(message_id)
        
        return jsonify({'message': 'Message marked as read'}), 200
    
    @message_bp.route('/unread-count', methods=['GET'])
    @token_required
    def get_unread_count():
        """Get unread message count"""
        user_id = get_current_user_id()
        count = message_model.get_unread_count(user_id)
        
        return jsonify({'unread_count': count}), 200
    
    @message_bp.route('/conversations', methods=['GET'])
    @token_required
    def get_conversations():
        """Get all conversations for current user"""
        user_id = get_current_user_id()
        conversations = message_model.get_user_conversations(user_id)
        
        formatted_conversations = []
        for conv in conversations:
            other_user_id = str(conv['_id'])
            last_msg = conv['last_message']
            
            # Try to get user info
            other_user = user_model.get_user_by_id(other_user_id)
            if not other_user:
                other_user = doctor_model.get_doctor_by_id(other_user_id)
            
            if other_user:
                formatted_conversations.append({
                    'other_user_id': other_user_id,
                    'other_user_name': other_user.get('anonymous_username') or other_user.get('name', 'Unknown'),
                    'last_message': {
                        'content': last_msg['content'],
                        'created_at': last_msg['created_at'].isoformat(),
                        'is_read': last_msg['is_read']
                    }
                })
        
        return jsonify({'conversations': formatted_conversations}), 200
    
    return message_bp
