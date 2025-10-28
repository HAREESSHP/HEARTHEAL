from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from bson import ObjectId

community_bp = Blueprint('community', __name__)

def init_community_routes(post_model, user_model):
    
    @community_bp.route('/posts', methods=['GET'])
    @token_required
    def get_posts():
        """Get community posts"""
        category = request.args.get('category')
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        skip = (page - 1) * limit
        
        if category:
            posts = post_model.get_posts_by_category(category, limit, skip)
        else:
            posts = post_model.get_all_posts(limit, skip)
        
        formatted_posts = []
        for post in posts:
            user = user_model.get_user_by_id(str(post['user_id']))
            
            formatted_posts.append({
                'id': str(post['_id']),
                'author': user['anonymous_username'] if (post['is_anonymous'] and user) else user['name'] if user else 'Unknown',
                'content': post['content'],
                'category': post['category'],
                'is_anonymous': post['is_anonymous'],
                'likes': post['likes'],
                'comments': post.get('comments', []),
                'created_at': post['created_at'].isoformat()
            })
        
        return jsonify({'posts': formatted_posts}), 200
    
    @community_bp.route('/posts', methods=['POST'])
    @token_required
    def create_post():
        """Create a new community post"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        content = data.get('content')
        category = data.get('category', 'General')
        is_anonymous = data.get('is_anonymous', True)
        
        if not content:
            return jsonify({'error': 'Content is required'}), 400
        
        post = post_model.create_post(user_id, content, category, is_anonymous)
        
        return jsonify({
            'message': 'Post created successfully',
            'post': {
                'id': str(post['_id']),
                'content': post['content'],
                'category': post['category'],
                'is_anonymous': post['is_anonymous'],
                'created_at': post['created_at'].isoformat()
            }
        }), 201
    
    @community_bp.route('/posts/<post_id>/like', methods=['POST'])
    @token_required
    def like_post(post_id):
        """Like a post"""
        post = post_model.get_post_by_id(post_id)
        
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        post_model.like_post(post_id)
        
        return jsonify({'message': 'Post liked successfully'}), 200
    
    @community_bp.route('/posts/<post_id>/comment', methods=['POST'])
    @token_required
    def add_comment(post_id):
        """Add a comment to a post"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        comment_text = data.get('comment')
        is_anonymous = data.get('is_anonymous', True)
        
        if not comment_text:
            return jsonify({'error': 'Comment is required'}), 400
        
        post = post_model.get_post_by_id(post_id)
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        post_model.add_comment(post_id, user_id, comment_text, is_anonymous)
        
        return jsonify({'message': 'Comment added successfully'}), 201
    
    @community_bp.route('/posts/<post_id>/report', methods=['POST'])
    @token_required
    def report_post(post_id):
        """Report a post"""
        post = post_model.get_post_by_id(post_id)
        
        if not post:
            return jsonify({'error': 'Post not found'}), 404
        
        post_model.report_post(post_id)
        
        return jsonify({'message': 'Post reported successfully'}), 200
    
    @community_bp.route('/categories', methods=['GET'])
    @token_required
    def get_categories():
        """Get available categories"""
        categories = [
            'Moving On',
            'Self Love',
            'Friend Zone',
            'New Beginnings',
            'Healing Journey',
            'Support & Advice',
            'Success Stories',
            'General'
        ]
        
        return jsonify({'categories': categories}), 200
    
    return community_bp
