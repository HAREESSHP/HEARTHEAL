from datetime import datetime
from bson import ObjectId

class Post:
    def __init__(self, db):
        self.collection = db.posts
        self._initialize_dummy_posts(db)
        
    def create_post(self, user_id, content, category, is_anonymous=True):
        """Create a community post"""
        post_data = {
            'user_id': ObjectId(user_id),
            'content': content,
            'category': category,  # 'Moving On', 'Self Love', 'Friend Zone', etc.
            'is_anonymous': is_anonymous,
            'likes': 0,
            'comments': [],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow(),
            'is_reported': False
        }
        
        result = self.collection.insert_one(post_data)
        post_data['_id'] = result.inserted_id
        return post_data
    
    def get_post_by_id(self, post_id):
        """Get post by ID"""
        return self.collection.find_one({'_id': ObjectId(post_id)})
    
    def get_posts_by_category(self, category, limit=20, skip=0):
        """Get posts by category"""
        return list(self.collection.find({
            'category': category,
            'is_reported': False
        }).sort('created_at', -1).skip(skip).limit(limit))
    
    def get_all_posts(self, limit=20, skip=0):
        """Get all posts"""
        return list(self.collection.find({
            'is_reported': False
        }).sort('created_at', -1).skip(skip).limit(limit))
    
    def add_comment(self, post_id, user_id, comment_text, is_anonymous=True):
        """Add a comment to a post"""
        comment = {
            'user_id': ObjectId(user_id),
            'comment': comment_text,
            'is_anonymous': is_anonymous,
            'created_at': datetime.utcnow()
        }
        
        self.collection.update_one(
            {'_id': ObjectId(post_id)},
            {
                '$push': {'comments': comment},
                '$set': {'updated_at': datetime.utcnow()}
            }
        )
        return True
    
    def like_post(self, post_id):
        """Increment post likes"""
        self.collection.update_one(
            {'_id': ObjectId(post_id)},
            {'$inc': {'likes': 1}}
        )
        return True
    
    def report_post(self, post_id):
        """Report a post"""
        self.collection.update_one(
            {'_id': ObjectId(post_id)},
            {'$set': {'is_reported': True}}
        )
        return True
    
    def _initialize_dummy_posts(self, db):
        """Create dummy posts if collection is empty"""
        if self.collection.count_documents({}) > 0:
            return  # Already have posts
        
        # Get or create dummy users
        users_collection = db.users
        
        # Create dummy users if they don't exist
        dummy_users = [
            {'name': 'Sarah M.', 'email': 'sarah@example.com'},
            {'name': 'Alex K.', 'email': 'alex@example.com'},
            {'name': 'Maya P.', 'email': 'maya@example.com'},
            {'name': 'Jordan T.', 'email': 'jordan@example.com'},
            {'name': 'Riley S.', 'email': 'riley@example.com'}
        ]
        
        user_ids = []
        for user in dummy_users:
            existing = users_collection.find_one({'email': user['email']})
            if existing:
                user_ids.append(existing['_id'])
            else:
                result = users_collection.insert_one({
                    'name': user['name'],
                    'email': user['email'],
                    'password': 'dummy',  # Not used
                    'role': 'user',
                    'created_at': datetime.utcnow()
                })
                user_ids.append(result.inserted_id)
        
        # Create dummy posts
        dummy_posts = [
            {
                'user_id': user_ids[0],
                'content': "Today marks 30 days since my breakup. I'm finally starting to feel like myself again. To anyone going through this - it gets better, I promise! 💖",
                'category': 'Moving On',
                'is_anonymous': False,
                'likes': 24,
                'comments': [
                    {
                        'user_id': user_ids[1],
                        'comment': "So proud of you! Keep going strong! 💪",
                        'is_anonymous': False,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[1],
                'content': "Just finished my first therapy session and I feel so relieved. If you're hesitating, please give it a try. Having someone to talk to makes such a difference.",
                'category': 'Self Love',
                'is_anonymous': False,
                'likes': 18,
                'comments': [],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[2],
                'content': "Struggling with anxiety today. The breathing exercises from the app really helped calm me down. Thank you HeartHeal! 🙏",
                'category': 'Mental Health',
                'is_anonymous': False,
                'likes': 31,
                'comments': [
                    {
                        'user_id': user_ids[3],
                        'comment': "You've got this! Breathing exercises are amazing. Stay strong! 💙",
                        'is_anonymous': False,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[3],
                'content': "Started journaling daily and it's been life-changing. I can actually see patterns in my emotions now. Highly recommend! 📝",
                'category': 'Self Love',
                'is_anonymous': False,
                'likes': 27,
                'comments': [],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': ObjectId(),  # Anonymous
                'content': "Finally told my crush how I feel. They said they need time to think. At least I was honest with myself and took the chance. No regrets!",
                'category': 'Friend Zone',
                'is_anonymous': True,
                'likes': 15,
                'comments': [
                    {
                        'user_id': ObjectId(),
                        'comment': "That takes courage! Proud of you for being honest! 🌟",
                        'is_anonymous': True,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[4],
                'content': "The music therapy feature is incredible! Telugu songs really help me relax after a stressful day. Thank you for this amazing platform! 🎵",
                'category': 'Mental Health',
                'is_anonymous': False,
                'likes': 22,
                'comments': [],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': ObjectId(),  # Anonymous
                'content': "Been in the friend zone for 2 years. Finally decided to move on and focus on myself. It hurts but I know it's the right decision.",
                'category': 'Friend Zone',
                'is_anonymous': True,
                'likes': 19,
                'comments': [
                    {
                        'user_id': ObjectId(),
                        'comment': "You deserve someone who chooses you first. Stay strong! ❤️",
                        'is_anonymous': True,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[0],
                'content': "Reading 'The Gifts of Imperfection' from the book library. It's exactly what I needed right now. Self-compassion is so important! 📚",
                'category': 'Self Love',
                'is_anonymous': False,
                'likes': 16,
                'comments': [],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': user_ids[2],
                'content': "Completed my first week of daily meditation. Feeling more centered and peaceful. Small steps lead to big changes! 🧘‍♀️",
                'category': 'Mental Health',
                'is_anonymous': False,
                'likes': 29,
                'comments': [
                    {
                        'user_id': user_ids[4],
                        'comment': "That's amazing! Keep up the great work! 🌟",
                        'is_anonymous': False,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            },
            {
                'user_id': ObjectId(),  # Anonymous
                'content': "Three months post-breakup and I'm finally happy again. To everyone struggling: healing takes time, but you will get there. Don't give up! 💪",
                'category': 'Moving On',
                'is_anonymous': True,
                'likes': 35,
                'comments': [
                    {
                        'user_id': ObjectId(),
                        'comment': "Thank you for sharing this. I needed to hear it today! 💖",
                        'is_anonymous': True,
                        'created_at': datetime.utcnow()
                    }
                ],
                'created_at': datetime.utcnow(),
                'updated_at': datetime.utcnow(),
                'is_reported': False
            }
        ]
        
        # Insert all dummy posts
        self.collection.insert_many(dummy_posts)
        print("✅ Initialized 10 dummy community posts")
