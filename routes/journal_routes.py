from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from utils.sentiment_analysis import SentimentAnalyzer
from bson import ObjectId

journal_bp = Blueprint('journal', __name__)
sentiment_analyzer = SentimentAnalyzer()

def init_journal_routes(journal_model, achievement_model):
    
    @journal_bp.route('/entries', methods=['GET'])
    @token_required
    def get_entries():
        """Get user's journal entries"""
        user_id = get_current_user_id()
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        skip = (page - 1) * limit
        
        entries = journal_model.get_user_entries(user_id, limit, skip)
        
        formatted_entries = []
        for entry in entries:
            formatted_entries.append({
                'id': str(entry['_id']),
                'title': entry['title'],
                'content': entry['content'],
                'mood': entry['mood'],
                'tags': entry.get('tags', []),
                'sentiment_score': entry.get('sentiment_score'),
                'word_count': entry.get('word_count', 0),
                'created_at': entry['created_at'].isoformat(),
                'updated_at': entry['updated_at'].isoformat()
            })
        
        return jsonify({'entries': formatted_entries}), 200
    
    @journal_bp.route('/entries', methods=['POST'])
    @token_required
    def create_entry():
        """Create a new journal entry"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        title = data.get('title')
        content = data.get('content')
        mood = data.get('mood')
        tags = data.get('tags', [])
        
        if not all([title, content, mood]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Create entry
        entry = journal_model.create_entry(user_id, title, content, mood, tags)
        
        # Perform sentiment analysis
        analysis = sentiment_analyzer.analyze_journal_entry(content)
        journal_model.update_sentiment(str(entry['_id']), analysis['sentiment']['score'])
        
        # Check for achievements
        # Check if this is first journal
        user_entries = journal_model.get_user_entries(user_id, limit=2)
        if len(user_entries) == 1:
            achievement_model.check_and_award_achievements(user_id, 'first_journal')
        
        return jsonify({
            'message': 'Journal entry created successfully',
            'entry': {
                'id': str(entry['_id']),
                'title': entry['title'],
                'sentiment_analysis': analysis,
                'created_at': entry['created_at'].isoformat()
            }
        }), 201
    
    @journal_bp.route('/entries/<entry_id>', methods=['GET'])
    @token_required
    def get_entry(entry_id):
        """Get a specific journal entry"""
        user_id = get_current_user_id()
        entry = journal_model.get_entry_by_id(entry_id)
        
        if not entry:
            return jsonify({'error': 'Entry not found'}), 404
        
        if str(entry['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        return jsonify({
            'entry': {
                'id': str(entry['_id']),
                'title': entry['title'],
                'content': entry['content'],
                'mood': entry['mood'],
                'tags': entry.get('tags', []),
                'sentiment_score': entry.get('sentiment_score'),
                'word_count': entry.get('word_count', 0),
                'created_at': entry['created_at'].isoformat(),
                'updated_at': entry['updated_at'].isoformat()
            }
        }), 200
    
    @journal_bp.route('/entries/<entry_id>', methods=['PUT'])
    @token_required
    def update_entry(entry_id):
        """Update a journal entry"""
        user_id = get_current_user_id()
        entry = journal_model.get_entry_by_id(entry_id)
        
        if not entry:
            return jsonify({'error': 'Entry not found'}), 404
        
        if str(entry['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        title = data.get('title')
        content = data.get('content')
        mood = data.get('mood')
        tags = data.get('tags')
        
        journal_model.update_entry(entry_id, title, content, mood, tags)
        
        # Re-analyze sentiment if content changed
        if content:
            analysis = sentiment_analyzer.analyze_journal_entry(content)
            journal_model.update_sentiment(entry_id, analysis['sentiment']['score'])
        
        return jsonify({'message': 'Entry updated successfully'}), 200
    
    @journal_bp.route('/entries/<entry_id>', methods=['DELETE'])
    @token_required
    def delete_entry(entry_id):
        """Delete a journal entry"""
        user_id = get_current_user_id()
        entry = journal_model.get_entry_by_id(entry_id)
        
        if not entry:
            return jsonify({'error': 'Entry not found'}), 404
        
        if str(entry['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        journal_model.delete_entry(entry_id)
        
        return jsonify({'message': 'Entry deleted successfully'}), 200
    
    @journal_bp.route('/analytics', methods=['GET'])
    @token_required
    def get_analytics():
        """Get journal analytics"""
        user_id = get_current_user_id()
        days = int(request.args.get('days', 30))
        
        analytics = journal_model.get_analytics(user_id, days)
        
        # Get sentiment trend
        entries = journal_model.get_user_entries(user_id, limit=100)
        trend = sentiment_analyzer.track_sentiment_trend(entries)
        
        if trend:
            analytics['sentiment_trend_analysis'] = trend
        
        return jsonify({'analytics': analytics}), 200
    
    return journal_bp
