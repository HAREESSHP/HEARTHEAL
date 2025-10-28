from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from bson import ObjectId

book_bp = Blueprint('book', __name__)

def init_book_routes(book_model):
    
    @book_bp.route('/all', methods=['GET'])
    @token_required
    def get_all_books():
        """Get all books"""
        category = request.args.get('category')
        limit = int(request.args.get('limit', 50))
        
        books = book_model.get_all_books(category, limit)
        
        formatted_books = []
        for book in books:
            formatted_books.append({
                'id': str(book['_id']),
                'title': book['title'],
                'author': book['author'],
                'emotion': book['emotion'],
                'category': book['category'],
                'description': book['description'],
                'cover_url': book['cover_url'],
                'rating': book['rating'],
                'pages': book['pages'],
                'tags': book['tags']
            })
        
        return jsonify({'books': formatted_books}), 200
    
    @book_bp.route('/by-emotion/<emotion>', methods=['GET'])
    @token_required
    def get_books_by_emotion(emotion):
        """Get books for specific emotion"""
        limit = int(request.args.get('limit', 10))
        
        books = book_model.get_books_by_emotion(emotion, limit)
        
        formatted_books = []
        for book in books:
            formatted_books.append({
                'id': str(book['_id']),
                'title': book['title'],
                'author': book['author'],
                'emotion': book['emotion'],
                'category': book['category'],
                'description': book['description'],
                'cover_url': book['cover_url'],
                'rating': book['rating'],
                'pages': book['pages'],
                'tags': book['tags']
            })
        
        return jsonify({'books': formatted_books, 'emotion': emotion}), 200
    
    @book_bp.route('/search', methods=['GET'])
    @token_required
    def search_books():
        """Search books"""
        query = request.args.get('q', '')
        limit = int(request.args.get('limit', 20))
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        books = book_model.search_books(query, limit)
        
        formatted_books = []
        for book in books:
            formatted_books.append({
                'id': str(book['_id']),
                'title': book['title'],
                'author': book['author'],
                'emotion': book['emotion'],
                'category': book['category'],
                'description': book['description'],
                'cover_url': book['cover_url'],
                'rating': book['rating'],
                'pages': book['pages'],
                'tags': book['tags']
            })
        
        return jsonify({'books': formatted_books, 'query': query}), 200
    
    @book_bp.route('/recommendations', methods=['GET'])
    @token_required
    def get_recommendations():
        """Get personalized book recommendations"""
        user_id = get_current_user_id()
        emotion = request.args.get('emotion', 'neutral')
        limit = int(request.args.get('limit', 10))
        
        books = book_model.get_personalized_recommendations(user_id, emotion, limit)
        
        formatted_books = []
        for book in books:
            formatted_books.append({
                'id': str(book['_id']),
                'title': book['title'],
                'author': book['author'],
                'emotion': book['emotion'],
                'category': book['category'],
                'description': book['description'],
                'cover_url': book['cover_url'],
                'rating': book['rating'],
                'pages': book['pages'],
                'tags': book['tags']
            })
        
        return jsonify({
            'books': formatted_books,
            'emotion': emotion,
            'personalized': True
        }), 200
    
    @book_bp.route('/preferences', methods=['GET'])
    @token_required
    def get_preferences():
        """Get user's book preferences"""
        user_id = get_current_user_id()
        preferences = book_model.get_user_preferences(user_id)
        
        if not preferences:
            return jsonify({
                'preferred_categories': [],
                'preferred_emotions': []
            }), 200
        
        return jsonify({
            'preferred_categories': preferences.get('preferred_categories', []),
            'preferred_emotions': preferences.get('preferred_emotions', [])
        }), 200
    
    @book_bp.route('/preferences', methods=['POST'])
    @token_required
    def save_preferences():
        """Save user's book preferences"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        preferred_categories = data.get('preferred_categories', [])
        preferred_emotions = data.get('preferred_emotions', [])
        
        book_model.save_user_preference(user_id, preferred_categories, preferred_emotions)
        
        return jsonify({'message': 'Preferences saved successfully'}), 200
    
    @book_bp.route('/reading-history', methods=['GET'])
    @token_required
    def get_reading_history():
        """Get user's reading history"""
        user_id = get_current_user_id()
        status = request.args.get('status')
        
        history = book_model.get_user_reading_history(user_id, status)
        
        formatted_history = []
        for item in history:
            book = book_model.get_book_by_id(str(item['book_id']))
            if book:
                formatted_history.append({
                    'id': str(item['_id']),
                    'book': {
                        'id': str(book['_id']),
                        'title': book['title'],
                        'author': book['author'],
                        'cover_url': book['cover_url']
                    },
                    'status': item['status'],
                    'started_at': item['started_at'].isoformat(),
                    'completed_at': item['completed_at'].isoformat() if item.get('completed_at') else None,
                    'rating': item.get('rating'),
                    'notes': item.get('notes')
                })
        
        return jsonify({'history': formatted_history}), 200
    
    @book_bp.route('/reading-history', methods=['POST'])
    @token_required
    def add_to_reading_history():
        """Add book to reading history"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        book_id = data.get('book_id')
        status = data.get('status', 'reading')
        
        if not book_id:
            return jsonify({'error': 'Book ID required'}), 400
        
        history_id = book_model.add_to_reading_history(user_id, book_id, status)
        
        return jsonify({
            'message': 'Added to reading history',
            'history_id': str(history_id)
        }), 201
    
    @book_bp.route('/reading-history/<book_id>', methods=['PUT'])
    @token_required
    def update_reading_status(book_id):
        """Update reading status"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        status = data.get('status')
        rating = data.get('rating')
        notes = data.get('notes')
        
        if not status:
            return jsonify({'error': 'Status required'}), 400
        
        book_model.update_reading_status(user_id, book_id, status, rating, notes)
        
        return jsonify({'message': 'Reading status updated'}), 200
    
    return book_bp
