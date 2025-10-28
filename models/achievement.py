from datetime import datetime
from bson import ObjectId

class Achievement:
    def __init__(self, db):
        self.collection = db.achievements
        self.user_achievements = db.user_achievements
        
        # Initialize default achievements
        self._initialize_achievements()
    
    def _initialize_achievements(self):
        """Create default achievements if they don't exist"""
        default_achievements = [
            {
                'name': 'First Step',
                'description': 'Created your account and started your wellness journey',
                'icon': '🌱',
                'category': 'getting_started',
                'points': 10
            },
            {
                'name': 'Journal Keeper',
                'description': 'Wrote your first journal entry',
                'icon': '📝',
                'category': 'journaling',
                'points': 15
            },
            {
                'name': 'Consistent Writer',
                'description': 'Wrote journal entries for 7 consecutive days',
                'icon': '✍️',
                'category': 'journaling',
                'points': 50
            },
            {
                'name': 'Community Member',
                'description': 'Made your first community post',
                'icon': '💬',
                'category': 'community',
                'points': 20
            },
            {
                'name': 'Supportive Soul',
                'description': 'Liked and commented on 10 posts',
                'icon': '❤️',
                'category': 'community',
                'points': 30
            },
            {
                'name': 'Mood Tracker',
                'description': 'Tracked your mood for 14 days',
                'icon': '😊',
                'category': 'wellness',
                'points': 40
            },
            {
                'name': 'Healing Progress',
                'description': 'Reached 50% healing progress',
                'icon': '🌟',
                'category': 'wellness',
                'points': 60
            },
            {
                'name': 'Wellness Warrior',
                'description': 'Reached 100% healing progress',
                'icon': '🏆',
                'category': 'wellness',
                'points': 100
            },
            {
                'name': 'Game Master',
                'description': 'Played stress-relief games 10 times',
                'icon': '🎮',
                'category': 'games',
                'points': 25
            },
            {
                'name': 'Meditation Guru',
                'description': 'Completed 20 meditation sessions',
                'icon': '🧘',
                'category': 'activities',
                'points': 45
            },
            {
                'name': 'Therapy Seeker',
                'description': 'Attended your first therapy session',
                'icon': '🩺',
                'category': 'therapy',
                'points': 35
            },
            {
                'name': 'Group Participant',
                'description': 'Joined your first group therapy session',
                'icon': '👥',
                'category': 'therapy',
                'points': 40
            },
            {
                'name': 'Music Lover',
                'description': 'Listened to 5 wellness playlists',
                'icon': '🎵',
                'category': 'activities',
                'points': 20
            },
            {
                'name': 'AI Friend',
                'description': 'Had 10 conversations with the AI chatbot',
                'icon': '🤖',
                'category': 'support',
                'points': 30
            },
            {
                'name': 'Milestone Maker',
                'description': 'Earned 500 total points',
                'icon': '⭐',
                'category': 'milestones',
                'points': 75
            }
        ]
        
        for achievement in default_achievements:
            if not self.collection.find_one({'name': achievement['name']}):
                self.collection.insert_one(achievement)
    
    def get_all_achievements(self):
        """Get all available achievements"""
        return list(self.collection.find())
    
    def award_achievement(self, user_id, achievement_name):
        """Award an achievement to a user"""
        achievement = self.collection.find_one({'name': achievement_name})
        if not achievement:
            return None
        
        # Check if user already has this achievement
        existing = self.user_achievements.find_one({
            'user_id': ObjectId(user_id),
            'achievement_id': achievement['_id']
        })
        
        if existing:
            return None  # Already awarded
        
        user_achievement = {
            'user_id': ObjectId(user_id),
            'achievement_id': achievement['_id'],
            'achievement_name': achievement['name'],
            'points': achievement['points'],
            'earned_at': datetime.utcnow()
        }
        
        result = self.user_achievements.insert_one(user_achievement)
        user_achievement['_id'] = result.inserted_id
        return user_achievement
    
    def get_user_achievements(self, user_id):
        """Get all achievements earned by a user"""
        user_achievements = list(self.user_achievements.find({
            'user_id': ObjectId(user_id)
        }).sort('earned_at', -1))
        
        # Enrich with achievement details
        for ua in user_achievements:
            achievement = self.collection.find_one({'_id': ua['achievement_id']})
            if achievement:
                ua['icon'] = achievement['icon']
                ua['description'] = achievement['description']
                ua['category'] = achievement['category']
        
        return user_achievements
    
    def get_user_stats(self, user_id):
        """Get user achievement statistics"""
        user_achievements = list(self.user_achievements.find({
            'user_id': ObjectId(user_id)
        }))
        
        total_points = sum(ua['points'] for ua in user_achievements)
        total_achievements = len(user_achievements)
        all_achievements = self.collection.count_documents({})
        
        return {
            'total_points': total_points,
            'achievements_earned': total_achievements,
            'total_achievements': all_achievements,
            'completion_percentage': round((total_achievements / all_achievements * 100), 2) if all_achievements > 0 else 0
        }
    
    def check_and_award_achievements(self, user_id, event_type, event_data=None):
        """Check and automatically award achievements based on user actions"""
        awarded = []
        
        # Logic for different achievement triggers
        if event_type == 'account_created':
            achievement = self.award_achievement(user_id, 'First Step')
            if achievement:
                awarded.append(achievement)
        
        elif event_type == 'first_journal':
            achievement = self.award_achievement(user_id, 'Journal Keeper')
            if achievement:
                awarded.append(achievement)
        
        elif event_type == 'first_post':
            achievement = self.award_achievement(user_id, 'Community Member')
            if achievement:
                awarded.append(achievement)
        
        elif event_type == 'first_therapy':
            achievement = self.award_achievement(user_id, 'Therapy Seeker')
            if achievement:
                awarded.append(achievement)
        
        elif event_type == 'first_group_session':
            achievement = self.award_achievement(user_id, 'Group Participant')
            if achievement:
                awarded.append(achievement)
        
        elif event_type == 'healing_progress' and event_data:
            progress = event_data.get('progress', 0)
            if progress >= 50:
                achievement = self.award_achievement(user_id, 'Healing Progress')
                if achievement:
                    awarded.append(achievement)
            if progress >= 100:
                achievement = self.award_achievement(user_id, 'Wellness Warrior')
                if achievement:
                    awarded.append(achievement)
        
        return awarded
