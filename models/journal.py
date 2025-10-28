from datetime import datetime
from bson import ObjectId

class Journal:
    def __init__(self, db):
        self.collection = db.journals
        
    def create_entry(self, user_id, title, content, mood, tags=None):
        """Create a journal entry"""
        entry_data = {
            'user_id': ObjectId(user_id),
            'title': title,
            'content': content,
            'mood': mood,
            'tags': tags or [],
            'sentiment_score': None,  # Will be filled by sentiment analysis
            'word_count': len(content.split()),
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = self.collection.insert_one(entry_data)
        entry_data['_id'] = result.inserted_id
        return entry_data
    
    def get_entry_by_id(self, entry_id):
        """Get journal entry by ID"""
        return self.collection.find_one({'_id': ObjectId(entry_id)})
    
    def get_user_entries(self, user_id, limit=50, skip=0):
        """Get all entries for a user"""
        return list(self.collection.find({
            'user_id': ObjectId(user_id)
        }).sort('created_at', -1).skip(skip).limit(limit))
    
    def update_entry(self, entry_id, title=None, content=None, mood=None, tags=None):
        """Update a journal entry"""
        update_data = {'updated_at': datetime.utcnow()}
        
        if title:
            update_data['title'] = title
        if content:
            update_data['content'] = content
            update_data['word_count'] = len(content.split())
        if mood:
            update_data['mood'] = mood
        if tags is not None:
            update_data['tags'] = tags
        
        self.collection.update_one(
            {'_id': ObjectId(entry_id)},
            {'$set': update_data}
        )
        return True
    
    def update_sentiment(self, entry_id, sentiment_score):
        """Update sentiment analysis score"""
        self.collection.update_one(
            {'_id': ObjectId(entry_id)},
            {'$set': {'sentiment_score': sentiment_score}}
        )
        return True
    
    def get_analytics(self, user_id, days=30):
        """Get journal analytics for user"""
        from datetime import timedelta
        start_date = datetime.utcnow() - timedelta(days=days)
        
        entries = list(self.collection.find({
            'user_id': ObjectId(user_id),
            'created_at': {'$gte': start_date}
        }))
        
        return {
            'total_entries': len(entries),
            'total_words': sum(e.get('word_count', 0) for e in entries),
            'mood_distribution': self._calculate_mood_distribution(entries),
            'sentiment_trend': self._calculate_sentiment_trend(entries),
            'most_used_tags': self._get_most_used_tags(entries)
        }
    
    def _calculate_mood_distribution(self, entries):
        """Calculate mood distribution"""
        moods = {}
        for entry in entries:
            mood = entry.get('mood', 'neutral')
            moods[mood] = moods.get(mood, 0) + 1
        return moods
    
    def _calculate_sentiment_trend(self, entries):
        """Calculate sentiment trend over time"""
        sentiments = []
        for entry in entries:
            if entry.get('sentiment_score') is not None:
                sentiments.append({
                    'date': entry['created_at'].isoformat(),
                    'score': entry['sentiment_score']
                })
        return sentiments
    
    def _get_most_used_tags(self, entries, limit=10):
        """Get most frequently used tags"""
        tags = {}
        for entry in entries:
            for tag in entry.get('tags', []):
                tags[tag] = tags.get(tag, 0) + 1
        
        sorted_tags = sorted(tags.items(), key=lambda x: x[1], reverse=True)
        return [{'tag': tag, 'count': count} for tag, count in sorted_tags[:limit]]
    
    def delete_entry(self, entry_id):
        """Delete a journal entry"""
        result = self.collection.delete_one({'_id': ObjectId(entry_id)})
        return result.deleted_count > 0
