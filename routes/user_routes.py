from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from bson import ObjectId

user_bp = Blueprint('user', __name__)

def init_user_routes(user_model, post_model):
    
    @user_bp.route('/profile', methods=['GET'])
    @token_required
    def get_profile():
        """Get user profile"""
        user_id = get_current_user_id()
        user = user_model.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'anonymous_username': user['anonymous_username'],
                'healing_progress': user.get('healing_progress', 0),
                'mood_history': user.get('mood_history', [])[-10:]  # Last 10 moods
            }
        }), 200
    
    @user_bp.route('/mood', methods=['POST'])
    @token_required
    def update_mood():
        """Update user mood"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        mood = data.get('mood')  # happy, sad, anxious, hopeful, etc.
        activity = data.get('activity')
        
        if not mood:
            return jsonify({'error': 'Mood is required'}), 400
        
        user_model.update_mood(user_id, mood, activity)
        
        return jsonify({'message': 'Mood updated successfully'}), 200
    
    @user_bp.route('/healing-progress', methods=['POST'])
    @token_required
    def update_healing_progress():
        """Update healing progress"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        progress = data.get('progress')
        
        if progress is None or not (0 <= progress <= 100):
            return jsonify({'error': 'Progress must be between 0 and 100'}), 400
        
        user_model.update_healing_progress(user_id, progress)
        
        return jsonify({'message': 'Healing progress updated successfully'}), 200
    
    @user_bp.route('/dashboard', methods=['GET'])
    @token_required
    def get_dashboard():
        """Get user dashboard data"""
        user_id = get_current_user_id()
        user = user_model.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get recent community posts
        recent_posts = post_model.get_all_posts(limit=5)
        
        # Format posts
        formatted_posts = []
        for post in recent_posts:
            formatted_posts.append({
                'id': str(post['_id']),
                'content': post['content'],
                'category': post['category'],
                'is_anonymous': post['is_anonymous'],
                'likes': post['likes'],
                'comments_count': len(post.get('comments', [])),
                'created_at': post['created_at'].isoformat()
            })
        
        return jsonify({
            'healing_progress': user.get('healing_progress', 0),
            'mood_history': user.get('mood_history', [])[-7:],  # Last 7 days
            'recent_posts': formatted_posts,
            'suggested_activities': [
                'Take a 10-minute meditation break',
                'Write in your journal',
                'Go for a walk',
                'Listen to healing music',
                'Connect with the community'
            ]
        }), 200
    
    return user_bp
