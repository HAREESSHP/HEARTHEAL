from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from utils.ai_chatbot import AIChatbot

chatbot_bp = Blueprint('chatbot', __name__)
ai_chatbot = AIChatbot()

def init_chatbot_routes(achievement_model):
    
    @chatbot_bp.route('/chat', methods=['POST'])
    @token_required
    def chat():
        """Chat with AI assistant"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        message = data.get('message')
        conversation_history = data.get('history', [])
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Check for crisis keywords
        if ai_chatbot.analyze_crisis(message):
            response = ai_chatbot.get_crisis_response()
            return jsonify({
                'response': response,
                'is_crisis': True
            }), 200
        
        # Get AI response
        response = ai_chatbot.get_response(message, conversation_history)
        
        return jsonify({
            'response': response,
            'is_crisis': False
        }), 200
    
    @chatbot_bp.route('/status', methods=['GET'])
    @token_required
    def get_status():
        """Check if AI chatbot is available"""
        return jsonify({
            'enabled': ai_chatbot.enabled,
            'message': 'AI chatbot is available' if ai_chatbot.enabled else 'Using fallback responses'
        }), 200
    
    return chatbot_bp
