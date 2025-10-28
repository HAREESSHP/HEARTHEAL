from datetime import datetime
from bson import ObjectId

class Book:
    def __init__(self, db):
        self.collection = db.books
        self.user_preferences = db.user_book_preferences
        self.reading_history = db.reading_history
        
        # Initialize default books
        self._initialize_books()
    
    def _initialize_books(self):
        """Create default book library if empty"""
        if self.collection.count_documents({}) == 0:
            default_books = [
                # Books for Anxiety
                {
                    'title': 'The Anxiety and Phobia Workbook',
                    'author': 'Edmund J. Bourne',
                    'emotion': 'anxious',
                    'category': 'self_help',
                    'description': 'A comprehensive guide to managing anxiety and phobias with practical exercises.',
                    'cover_url': 'https://via.placeholder.com/200x300/FFB6C1/FFFFFF?text=Anxiety+Workbook',
                    'rating': 4.5,
                    'pages': 480,
                    'tags': ['anxiety', 'coping', 'exercises', 'mental_health']
                },
                {
                    'title': 'Dare: The New Way to End Anxiety',
                    'author': 'Barry McDonagh',
                    'emotion': 'anxious',
                    'category': 'self_help',
                    'description': 'A revolutionary approach to overcoming anxiety and panic attacks.',
                    'cover_url': 'https://via.placeholder.com/200x300/87CEEB/FFFFFF?text=Dare',
                    'rating': 4.7,
                    'pages': 256,
                    'tags': ['anxiety', 'panic', 'recovery', 'techniques']
                },
                
                # Books for Sadness/Depression
                {
                    'title': 'Feeling Good: The New Mood Therapy',
                    'author': 'David D. Burns',
                    'emotion': 'sad',
                    'category': 'self_help',
                    'description': 'Clinically proven techniques to overcome depression and boost self-esteem.',
                    'cover_url': 'https://via.placeholder.com/200x300/90EE90/FFFFFF?text=Feeling+Good',
                    'rating': 4.6,
                    'pages': 736,
                    'tags': ['depression', 'CBT', 'mood', 'therapy']
                },
                {
                    'title': 'The Upward Spiral',
                    'author': 'Alex Korb',
                    'emotion': 'sad',
                    'category': 'self_help',
                    'description': 'Using neuroscience to reverse the course of depression, one small change at a time.',
                    'cover_url': 'https://via.placeholder.com/200x300/DDA0DD/FFFFFF?text=Upward+Spiral',
                    'rating': 4.4,
                    'pages': 240,
                    'tags': ['depression', 'neuroscience', 'habits', 'recovery']
                },
                
                # Books for Stress
                {
                    'title': 'The Relaxation and Stress Reduction Workbook',
                    'author': 'Martha Davis',
                    'emotion': 'stressed',
                    'category': 'self_help',
                    'description': 'Proven techniques for managing stress and anxiety.',
                    'cover_url': 'https://via.placeholder.com/200x300/FFD700/FFFFFF?text=Stress+Reduction',
                    'rating': 4.5,
                    'pages': 400,
                    'tags': ['stress', 'relaxation', 'mindfulness', 'techniques']
                },
                {
                    'title': 'Why Zebras Don\'t Get Ulcers',
                    'author': 'Robert M. Sapolsky',
                    'emotion': 'stressed',
                    'category': 'psychology',
                    'description': 'An updated guide to stress, stress-related diseases, and coping.',
                    'cover_url': 'https://via.placeholder.com/200x300/FFA07A/FFFFFF?text=Zebras',
                    'rating': 4.6,
                    'pages': 560,
                    'tags': ['stress', 'science', 'health', 'coping']
                },
                
                # Books for Happiness/Growth
                {
                    'title': 'The Happiness Project',
                    'author': 'Gretchen Rubin',
                    'emotion': 'happy',
                    'category': 'self_improvement',
                    'description': 'A year-long experiment to discover what leads to true contentment.',
                    'cover_url': 'https://via.placeholder.com/200x300/FFB6C1/FFFFFF?text=Happiness+Project',
                    'rating': 4.3,
                    'pages': 320,
                    'tags': ['happiness', 'habits', 'life', 'joy']
                },
                {
                    'title': 'Atomic Habits',
                    'author': 'James Clear',
                    'emotion': 'hopeful',
                    'category': 'self_improvement',
                    'description': 'Tiny changes, remarkable results. Build good habits and break bad ones.',
                    'cover_url': 'https://via.placeholder.com/200x300/4169E1/FFFFFF?text=Atomic+Habits',
                    'rating': 4.8,
                    'pages': 320,
                    'tags': ['habits', 'growth', 'productivity', 'change']
                },
                
                # Mindfulness & Meditation
                {
                    'title': 'The Power of Now',
                    'author': 'Eckhart Tolle',
                    'emotion': 'neutral',
                    'category': 'mindfulness',
                    'description': 'A guide to spiritual enlightenment and living in the present moment.',
                    'cover_url': 'https://via.placeholder.com/200x300/9370DB/FFFFFF?text=Power+of+Now',
                    'rating': 4.5,
                    'pages': 236,
                    'tags': ['mindfulness', 'present', 'spirituality', 'awareness']
                },
                {
                    'title': 'Wherever You Go, There You Are',
                    'author': 'Jon Kabat-Zinn',
                    'emotion': 'neutral',
                    'category': 'mindfulness',
                    'description': 'Mindfulness meditation in everyday life.',
                    'cover_url': 'https://via.placeholder.com/200x300/20B2AA/FFFFFF?text=Mindfulness',
                    'rating': 4.4,
                    'pages': 304,
                    'tags': ['mindfulness', 'meditation', 'peace', 'awareness']
                },
                
                # Relationships & Healing
                {
                    'title': 'Attached',
                    'author': 'Amir Levine',
                    'emotion': 'sad',
                    'category': 'relationships',
                    'description': 'Understanding attachment styles and how they shape our relationships.',
                    'cover_url': 'https://via.placeholder.com/200x300/FF69B4/FFFFFF?text=Attached',
                    'rating': 4.5,
                    'pages': 304,
                    'tags': ['relationships', 'attachment', 'love', 'healing']
                },
                {
                    'title': 'The Body Keeps the Score',
                    'author': 'Bessel van der Kolk',
                    'emotion': 'sad',
                    'category': 'trauma',
                    'description': 'Brain, mind, and body in the healing of trauma.',
                    'cover_url': 'https://via.placeholder.com/200x300/8B4513/FFFFFF?text=Body+Score',
                    'rating': 4.7,
                    'pages': 464,
                    'tags': ['trauma', 'healing', 'therapy', 'recovery']
                },
                
                # Inspirational
                {
                    'title': 'Man\'s Search for Meaning',
                    'author': 'Viktor E. Frankl',
                    'emotion': 'hopeful',
                    'category': 'philosophy',
                    'description': 'Finding purpose and meaning even in the darkest times.',
                    'cover_url': 'https://via.placeholder.com/200x300/DAA520/FFFFFF?text=Meaning',
                    'rating': 4.8,
                    'pages': 200,
                    'tags': ['meaning', 'purpose', 'resilience', 'hope']
                },
                {
                    'title': 'The Gifts of Imperfection',
                    'author': 'Brené Brown',
                    'emotion': 'hopeful',
                    'category': 'self_help',
                    'description': 'Let go of who you think you\'re supposed to be and embrace who you are.',
                    'cover_url': 'https://via.placeholder.com/200x300/FF6347/FFFFFF?text=Imperfection',
                    'rating': 4.6,
                    'pages': 160,
                    'tags': ['self_love', 'authenticity', 'courage', 'vulnerability']
                },
                
                # Anger Management
                {
                    'title': 'The Cow in the Parking Lot',
                    'author': 'Susan Edmiston',
                    'emotion': 'angry',
                    'category': 'self_help',
                    'description': 'A Zen approach to overcoming anger.',
                    'cover_url': 'https://via.placeholder.com/200x300/DC143C/FFFFFF?text=Cow+Parking',
                    'rating': 4.3,
                    'pages': 176,
                    'tags': ['anger', 'zen', 'calm', 'peace']
                }
            ]
            
            self.collection.insert_many(default_books)
    
    def get_books_by_emotion(self, emotion, limit=10):
        """Get books recommended for specific emotion"""
        return list(self.collection.find({
            'emotion': emotion
        }).limit(limit))
    
    def get_all_books(self, category=None, limit=50):
        """Get all books, optionally filtered by category"""
        query = {}
        if category:
            query['category'] = category
        
        return list(self.collection.find(query).limit(limit))
    
    def search_books(self, query, limit=20):
        """Search books by title, author, or tags"""
        search_query = {
            '$or': [
                {'title': {'$regex': query, '$options': 'i'}},
                {'author': {'$regex': query, '$options': 'i'}},
                {'tags': {'$regex': query, '$options': 'i'}}
            ]
        }
        
        return list(self.collection.find(search_query).limit(limit))
    
    def get_book_by_id(self, book_id):
        """Get specific book"""
        return self.collection.find_one({'_id': ObjectId(book_id)})
    
    def save_user_preference(self, user_id, preferred_categories, preferred_emotions):
        """Save user's book preferences"""
        preference = {
            'user_id': ObjectId(user_id),
            'preferred_categories': preferred_categories,
            'preferred_emotions': preferred_emotions,
            'updated_at': datetime.utcnow()
        }
        
        self.user_preferences.update_one(
            {'user_id': ObjectId(user_id)},
            {'$set': preference},
            upsert=True
        )
        return True
    
    def get_user_preferences(self, user_id):
        """Get user's book preferences"""
        return self.user_preferences.find_one({'user_id': ObjectId(user_id)})
    
    def add_to_reading_history(self, user_id, book_id, status='reading'):
        """Add book to user's reading history"""
        history = {
            'user_id': ObjectId(user_id),
            'book_id': ObjectId(book_id),
            'status': status,  # reading, completed, wishlist
            'started_at': datetime.utcnow(),
            'completed_at': None,
            'rating': None,
            'notes': None
        }
        
        result = self.reading_history.insert_one(history)
        return result.inserted_id
    
    def update_reading_status(self, user_id, book_id, status, rating=None, notes=None):
        """Update reading status"""
        update_data = {
            'status': status,
            'updated_at': datetime.utcnow()
        }
        
        if status == 'completed':
            update_data['completed_at'] = datetime.utcnow()
        
        if rating:
            update_data['rating'] = rating
        
        if notes:
            update_data['notes'] = notes
        
        self.reading_history.update_one(
            {
                'user_id': ObjectId(user_id),
                'book_id': ObjectId(book_id)
            },
            {'$set': update_data}
        )
        return True
    
    def get_user_reading_history(self, user_id, status=None):
        """Get user's reading history"""
        query = {'user_id': ObjectId(user_id)}
        if status:
            query['status'] = status
        
        return list(self.reading_history.find(query).sort('started_at', -1))
    
    def get_personalized_recommendations(self, user_id, current_emotion, limit=10):
        """Get personalized book recommendations based on user preferences and current emotion"""
        preferences = self.get_user_preferences(user_id)
        
        # Build query based on preferences and emotion
        query = {'emotion': current_emotion}
        
        if preferences and preferences.get('preferred_categories'):
            query['category'] = {'$in': preferences['preferred_categories']}
        
        # Get books user hasn't read
        reading_history = self.get_user_reading_history(user_id)
        read_book_ids = [h['book_id'] for h in reading_history]
        
        if read_book_ids:
            query['_id'] = {'$nin': read_book_ids}
        
        return list(self.collection.find(query).limit(limit))
