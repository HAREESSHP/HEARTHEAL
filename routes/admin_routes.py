from flask import Blueprint, request, jsonify
from utils.auth import role_required, get_current_user_id
from bson import ObjectId

admin_bp = Blueprint('admin', __name__)

def init_admin_routes(user_model, doctor_model, post_model):
    
    @admin_bp.route('/doctors/pending', methods=['GET'])
    @role_required('admin')
    def get_pending_doctors():
        """Get doctors pending verification"""
        doctors = doctor_model.get_all_doctors(verified_only=False)
        
        pending_doctors = []
        for doctor in doctors:
            if not doctor.get('is_verified', False):
                pending_doctors.append({
                    'id': str(doctor['_id']),
                    'name': doctor['name'],
                    'email': doctor['email'],
                    'specialization': doctor['specialization'],
                    'license_number': doctor['license_number'],
                    'created_at': doctor['created_at'].isoformat()
                })
        
        return jsonify({'pending_doctors': pending_doctors}), 200
    
    @admin_bp.route('/doctors/<doctor_id>/verify', methods=['PUT'])
    @role_required('admin')
    def verify_doctor(doctor_id):
        """Verify a doctor"""
        doctor = doctor_model.get_doctor_by_id(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        doctor_model.verify_doctor(doctor_id)
        
        return jsonify({'message': 'Doctor verified successfully'}), 200
    
    @admin_bp.route('/users', methods=['GET'])
    @role_required('admin')
    def get_all_users():
        """Get all users"""
        users = user_model.get_all_users(role='user')
        
        formatted_users = []
        for user in users:
            formatted_users.append({
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'anonymous_username': user['anonymous_username'],
                'created_at': user['created_at'].isoformat(),
                'is_active': user.get('is_active', True)
            })
        
        return jsonify({'users': formatted_users}), 200
    
    @admin_bp.route('/doctors', methods=['GET'])
    @role_required('admin')
    def get_all_doctors():
        """Get all doctors"""
        doctors = doctor_model.get_all_doctors()
        
        formatted_doctors = []
        for doctor in doctors:
            formatted_doctors.append({
                'id': str(doctor['_id']),
                'name': doctor['name'],
                'email': doctor['email'],
                'specialization': doctor['specialization'],
                'is_verified': doctor.get('is_verified', False),
                'total_consultations': doctor.get('total_consultations', 0),
                'created_at': doctor['created_at'].isoformat()
            })
        
        return jsonify({'doctors': formatted_doctors}), 200
    
    @admin_bp.route('/posts/reported', methods=['GET'])
    @role_required('admin')
    def get_reported_posts():
        """Get reported posts"""
        # Get all posts including reported ones
        all_posts = list(post_model.collection.find({'is_reported': True}))
        
        formatted_posts = []
        for post in all_posts:
            user = user_model.get_user_by_id(str(post['user_id']))
            formatted_posts.append({
                'id': str(post['_id']),
                'author': user['name'] if user else 'Unknown',
                'content': post['content'],
                'category': post['category'],
                'created_at': post['created_at'].isoformat()
            })
        
        return jsonify({'reported_posts': formatted_posts}), 200
    
    @admin_bp.route('/posts/<post_id>', methods=['DELETE'])
    @role_required('admin')
    def delete_post(post_id):
        """Delete a post"""
        result = post_model.collection.delete_one({'_id': ObjectId(post_id)})
        
        if result.deleted_count == 0:
            return jsonify({'error': 'Post not found'}), 404
        
        return jsonify({'message': 'Post deleted successfully'}), 200
    
    @admin_bp.route('/stats', methods=['GET'])
    @role_required('admin')
    def get_stats():
        """Get platform statistics"""
        total_users = user_model.collection.count_documents({'role': 'user'})
        total_doctors = doctor_model.collection.count_documents({})
        verified_doctors = doctor_model.collection.count_documents({'is_verified': True})
        total_posts = post_model.collection.count_documents({})
        reported_posts = post_model.collection.count_documents({'is_reported': True})
        
        return jsonify({
            'total_users': total_users,
            'total_doctors': total_doctors,
            'verified_doctors': verified_doctors,
            'pending_doctors': total_doctors - verified_doctors,
            'total_posts': total_posts,
            'reported_posts': reported_posts
        }), 200
    
    return admin_bp
