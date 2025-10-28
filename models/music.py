from datetime import datetime
from bson import ObjectId

class Music:
    def __init__(self, db):
        self.collection = db.music_library
        self.user_playlists = db.user_playlists
        self.listening_history = db.listening_history
        
        # Initialize default Telugu songs
        self._initialize_music()
    
    def _initialize_music(self):
        """Create default Telugu music library if empty"""
        if self.collection.count_documents({}) == 0:
            default_songs = [
                # Happy/Energetic Telugu Songs
                {
                    'title': 'Butta Bomma',
                    'artist': 'Armaan Malik',
                    'movie': 'Ala Vaikunthapurramuloo',
                    'youtube_id': 'OQMp4oo-QDQ',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:18',
                    'thumbnail': 'https://img.youtube.com/vi/OQMp4oo-QDQ/maxresdefault.jpg',
                    'tags': ['romantic', 'energetic', 'dance']
                },
                {
                    'title': 'Ramuloo Ramulaa',
                    'artist': 'Anurag Kulkarni, Mangli',
                    'movie': 'Ala Vaikunthapurramuloo',
                    'youtube_id': 'OsEVmLfccOI',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:32',
                    'thumbnail': 'https://img.youtube.com/vi/OsEVmLfccOI/maxresdefault.jpg',
                    'tags': ['folk', 'energetic', 'celebration']
                },
                {
                    'title': 'Samajavaragamana',
                    'artist': 'Sid Sriram',
                    'movie': 'Ala Vaikunthapurramuloo',
                    'youtube_id': 'HiqEsZRjKVw',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:28',
                    'thumbnail': 'https://img.youtube.com/vi/HiqEsZRjKVw/maxresdefault.jpg',
                    'tags': ['romantic', 'melodious', 'soothing']
                },
                
                # Sad/Emotional Telugu Songs
                {
                    'title': 'Nee Kannu Neeli Samudram',
                    'artist': 'Sid Sriram',
                    'movie': 'Uppena',
                    'youtube_id': 'CJrVZCbKxsE',
                    'emotion': 'sad',
                    'language': 'telugu',
                    'duration': '4:45',
                    'thumbnail': 'https://img.youtube.com/vi/CJrVZCbKxsE/maxresdefault.jpg',
                    'tags': ['emotional', 'heartbreak', 'melodious']
                },
                {
                    'title': 'Inkem Inkem',
                    'artist': 'Sid Sriram',
                    'movie': 'Geetha Govindam',
                    'youtube_id': 'liHRN2TK_8g',
                    'emotion': 'sad',
                    'language': 'telugu',
                    'duration': '4:12',
                    'thumbnail': 'https://img.youtube.com/vi/liHRN2TK_8g/maxresdefault.jpg',
                    'tags': ['romantic', 'emotional', 'soulful']
                },
                {
                    'title': 'Priyathama Priyathama',
                    'artist': 'Sid Sriram',
                    'movie': 'Majili',
                    'youtube_id': 'RI0xYRoUy4I',
                    'emotion': 'sad',
                    'language': 'telugu',
                    'duration': '4:38',
                    'thumbnail': 'https://img.youtube.com/vi/RI0xYRoUy4I/maxresdefault.jpg',
                    'tags': ['heartbreak', 'emotional', 'pain']
                },
                
                # Hopeful/Inspirational Telugu Songs
                {
                    'title': 'Srivalli',
                    'artist': 'Javed Ali',
                    'movie': 'Pushpa',
                    'youtube_id': 'cPzxURbGKqU',
                    'emotion': 'hopeful',
                    'language': 'telugu',
                    'duration': '4:15',
                    'thumbnail': 'https://img.youtube.com/vi/cPzxURbGKqU/maxresdefault.jpg',
                    'tags': ['romantic', 'hopeful', 'melodious']
                },
                {
                    'title': 'Oo Antava',
                    'artist': 'Indravathi Chauhan',
                    'movie': 'Pushpa',
                    'youtube_id': 'BddP6PYo2gs',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '3:42',
                    'thumbnail': 'https://img.youtube.com/vi/BddP6PYo2gs/maxresdefault.jpg',
                    'tags': ['item', 'energetic', 'dance']
                },
                {
                    'title': 'Kalaavathi',
                    'artist': 'Sid Sriram',
                    'movie': 'Sarkaru Vaari Paata',
                    'youtube_id': 'Kp_wKopYVsk',
                    'emotion': 'hopeful',
                    'language': 'telugu',
                    'duration': '4:20',
                    'thumbnail': 'https://img.youtube.com/vi/Kp_wKopYVsk/maxresdefault.jpg',
                    'tags': ['romantic', 'uplifting', 'melodious']
                },
                
                # Calm/Relaxing Telugu Songs
                {
                    'title': 'Choosi Chudangane',
                    'artist': 'Sid Sriram',
                    'movie': 'Chalo',
                    'youtube_id': 'BVbamXQPKxA',
                    'emotion': 'neutral',
                    'language': 'telugu',
                    'duration': '4:25',
                    'thumbnail': 'https://img.youtube.com/vi/BVbamXQPKxA/maxresdefault.jpg',
                    'tags': ['romantic', 'calm', 'soothing']
                },
                {
                    'title': 'Ninnila',
                    'artist': 'Sid Sriram',
                    'movie': 'Tholi Prema',
                    'youtube_id': 'JJl2nCHZb_o',
                    'emotion': 'neutral',
                    'language': 'telugu',
                    'duration': '4:10',
                    'thumbnail': 'https://img.youtube.com/vi/JJl2nCHZb_o/maxresdefault.jpg',
                    'tags': ['romantic', 'peaceful', 'melodious']
                },
                
                # Energetic/Motivational Telugu Songs
                {
                    'title': 'Daakko Daakko Meka',
                    'artist': 'Devi Sri Prasad',
                    'movie': 'Pushpa',
                    'youtube_id': 'gIoQGs8lvxk',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:05',
                    'thumbnail': 'https://img.youtube.com/vi/gIoQGs8lvxk/maxresdefault.jpg',
                    'tags': ['folk', 'energetic', 'motivational']
                },
                {
                    'title': 'Seeti Maar',
                    'artist': 'Devi Sri Prasad',
                    'movie': 'Radhe Shyam',
                    'youtube_id': 'xRBiPpOe8Oc',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '3:58',
                    'thumbnail': 'https://img.youtube.com/vi/xRBiPpOe8Oc/maxresdefault.jpg',
                    'tags': ['dance', 'energetic', 'party']
                },
                {
                    'title': 'Rang De',
                    'artist': 'Devi Sri Prasad',
                    'movie': 'Rang De',
                    'youtube_id': 'Wd_5Qs_YQxk',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:22',
                    'thumbnail': 'https://img.youtube.com/vi/Wd_5Qs_YQxk/maxresdefault.jpg',
                    'tags': ['romantic', 'colorful', 'energetic']
                },
                
                # More Emotional/Sad Songs
                {
                    'title': 'Vachinde',
                    'artist': 'Madhu Priya',
                    'movie': 'Fidaa',
                    'youtube_id': 'NW0jMTkGvbc',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:18',
                    'thumbnail': 'https://img.youtube.com/vi/NW0jMTkGvbc/maxresdefault.jpg',
                    'tags': ['romantic', 'folk', 'melodious']
                },
                {
                    'title': 'Yenti Yenti',
                    'artist': 'Chinmayi',
                    'movie': 'Geetha Govindam',
                    'youtube_id': 'lGbuO-EB4YA',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:05',
                    'thumbnail': 'https://img.youtube.com/vi/lGbuO-EB4YA/maxresdefault.jpg',
                    'tags': ['romantic', 'sweet', 'melodious']
                },
                
                # Devotional/Peaceful
                {
                    'title': 'Om Namah Shivaya',
                    'artist': 'Various',
                    'movie': 'Devotional',
                    'youtube_id': 'YP5kfAMTs4w',
                    'emotion': 'neutral',
                    'language': 'telugu',
                    'duration': '5:00',
                    'thumbnail': 'https://img.youtube.com/vi/YP5kfAMTs4w/maxresdefault.jpg',
                    'tags': ['devotional', 'peaceful', 'meditation']
                },
                
                # More Recent Hits
                {
                    'title': 'Arabic Kuthu',
                    'artist': 'Anirudh, Jonita Gandhi',
                    'movie': 'Beast (Telugu)',
                    'youtube_id': 'WyS_MkJFmPw',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '3:45',
                    'thumbnail': 'https://img.youtube.com/vi/WyS_MkJFmPw/maxresdefault.jpg',
                    'tags': ['dance', 'energetic', 'party']
                },
                {
                    'title': 'Kaavaalaa',
                    'artist': 'Shilpa Rao, Anirudh',
                    'movie': 'Jailer (Telugu)',
                    'youtube_id': 'KBiQ4W8_cqA',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '4:12',
                    'thumbnail': 'https://img.youtube.com/vi/KBiQ4W8_cqA/maxresdefault.jpg',
                    'tags': ['item', 'energetic', 'dance']
                },
                {
                    'title': 'Naa Ready',
                    'artist': 'Anirudh',
                    'movie': 'Leo (Telugu)',
                    'youtube_id': 'YBF4smkvZ_E',
                    'emotion': 'happy',
                    'language': 'telugu',
                    'duration': '3:58',
                    'thumbnail': 'https://img.youtube.com/vi/YBF4smkvZ_E/maxresdefault.jpg',
                    'tags': ['mass', 'energetic', 'powerful']
                }
            ]
            
            self.collection.insert_many(default_songs)
    
    def get_songs_by_emotion(self, emotion, limit=20):
        """Get songs for specific emotion"""
        return list(self.collection.find({
            'emotion': emotion,
            'language': 'telugu'
        }).limit(limit))
    
    def get_all_songs(self, limit=50):
        """Get all Telugu songs"""
        return list(self.collection.find({
            'language': 'telugu'
        }).limit(limit))
    
    def search_songs(self, query, limit=20):
        """Search songs by title, artist, or movie"""
        search_query = {
            '$and': [
                {'language': 'telugu'},
                {
                    '$or': [
                        {'title': {'$regex': query, '$options': 'i'}},
                        {'artist': {'$regex': query, '$options': 'i'}},
                        {'movie': {'$regex': query, '$options': 'i'}},
                        {'tags': {'$regex': query, '$options': 'i'}}
                    ]
                }
            ]
        }
        
        return list(self.collection.find(search_query).limit(limit))
    
    def get_song_by_id(self, song_id):
        """Get specific song"""
        return self.collection.find_one({'_id': ObjectId(song_id)})
    
    def add_to_listening_history(self, user_id, song_id):
        """Add song to listening history"""
        history = {
            'user_id': ObjectId(user_id),
            'song_id': ObjectId(song_id),
            'played_at': datetime.utcnow()
        }
        
        self.listening_history.insert_one(history)
        return True
    
    def get_listening_history(self, user_id, limit=50):
        """Get user's listening history"""
        history = list(self.listening_history.find({
            'user_id': ObjectId(user_id)
        }).sort('played_at', -1).limit(limit))
        
        # Enrich with song details
        for item in history:
            song = self.get_song_by_id(str(item['song_id']))
            if song:
                item['song'] = song
        
        return history
    
    def create_playlist(self, user_id, name, song_ids):
        """Create user playlist"""
        playlist = {
            'user_id': ObjectId(user_id),
            'name': name,
            'song_ids': [ObjectId(sid) for sid in song_ids],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = self.user_playlists.insert_one(playlist)
        return result.inserted_id
    
    def get_user_playlists(self, user_id):
        """Get user's playlists"""
        return list(self.user_playlists.find({
            'user_id': ObjectId(user_id)
        }).sort('created_at', -1))
    
    def get_personalized_recommendations(self, user_id, emotion, limit=15):
        """Get personalized song recommendations"""
        # Get songs for the emotion
        songs = self.get_songs_by_emotion(emotion, limit)
        
        # Get listening history to avoid repeats
        history = self.get_listening_history(user_id, 20)
        played_song_ids = [str(h['song_id']) for h in history]
        
        # Filter out recently played songs
        recommendations = [s for s in songs if str(s['_id']) not in played_song_ids]
        
        # If not enough, add some from history
        if len(recommendations) < limit:
            recommendations.extend(songs[:limit - len(recommendations)])
        
        return recommendations[:limit]
