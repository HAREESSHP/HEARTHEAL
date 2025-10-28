from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id

achievement_bp = Blueprint('achievement', __name__)

def init_achievement_routes(achievement_model):
    
    @achievement_bp.route('/all', methods=['GET'])
    @token_required
    def get_all_achievements():
        """Get all available achievements"""
        achievements = achievement_model.get_all_achievements()
        
        formatted = []
        for achievement in achievements:
            formatted.append({
                'id': str(achievement['_id']),
                'name': achievement['name'],
                'description': achievement['description'],
                'icon': achievement['icon'],
                'category': achievement['category'],
                'points': achievement['points']
            })
        
        return jsonify({'achievements': formatted}), 200
    
    @achievement_bp.route('/my-achievements', methods=['GET'])
    @token_required
    def get_my_achievements():
        """Get user's earned achievements"""
        user_id = get_current_user_id()
        achievements = achievement_model.get_user_achievements(user_id)
        
        formatted = []
        for achievement in achievements:
            formatted.append({
                'id': str(achievement['_id']),
                'name': achievement['achievement_name'],
                'description': achievement.get('description', ''),
                'icon': achievement.get('icon', '🏆'),
                'category': achievement.get('category', 'general'),
                'points': achievement['points'],
                'earned_at': achievement['earned_at'].isoformat()
            })
        
        return jsonify({'achievements': formatted}), 200
    
    @achievement_bp.route('/stats', methods=['GET'])
    @token_required
    def get_stats():
        """Get user achievement statistics"""
        user_id = get_current_user_id()
        stats = achievement_model.get_user_stats(user_id)
        
        return jsonify({'stats': stats}), 200
    
    return achievement_bp
