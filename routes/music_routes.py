from flask import Blueprint, request, jsonify
from utils.auth import token_required, get_current_user_id
from bson import ObjectId

music_bp = Blueprint('music', __name__)

def init_music_routes(music_model):
    
    @music_bp.route('/all', methods=['GET'])
    @token_required
    def get_all_songs():
        """Get all Telugu songs"""
        limit = int(request.args.get('limit', 50))
        
        songs = music_model.get_all_songs(limit)
        
        formatted_songs = []
        for song in songs:
            formatted_songs.append({
                'id': str(song['_id']),
                'title': song['title'],
                'artist': song['artist'],
                'movie': song['movie'],
                'youtube_id': song['youtube_id'],
                'emotion': song['emotion'],
                'duration': song['duration'],
                'thumbnail': song['thumbnail'],
                'tags': song['tags']
            })
        
        return jsonify({'songs': formatted_songs}), 200
    
    @music_bp.route('/by-emotion/<emotion>', methods=['GET'])
    @token_required
    def get_songs_by_emotion(emotion):
        """Get songs for specific emotion"""
        limit = int(request.args.get('limit', 20))
        
        songs = music_model.get_songs_by_emotion(emotion, limit)
        
        formatted_songs = []
        for song in songs:
            formatted_songs.append({
                'id': str(song['_id']),
                'title': song['title'],
                'artist': song['artist'],
                'movie': song['movie'],
                'youtube_id': song['youtube_id'],
                'emotion': song['emotion'],
                'duration': song['duration'],
                'thumbnail': song['thumbnail'],
                'tags': song['tags']
            })
        
        return jsonify({'songs': formatted_songs, 'emotion': emotion}), 200
    
    @music_bp.route('/search', methods=['GET'])
    @token_required
    def search_songs():
        """Search Telugu songs"""
        query = request.args.get('q', '')
        limit = int(request.args.get('limit', 20))
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        songs = music_model.search_songs(query, limit)
        
        formatted_songs = []
        for song in songs:
            formatted_songs.append({
                'id': str(song['_id']),
                'title': song['title'],
                'artist': song['artist'],
                'movie': song['movie'],
                'youtube_id': song['youtube_id'],
                'emotion': song['emotion'],
                'duration': song['duration'],
                'thumbnail': song['thumbnail'],
                'tags': song['tags']
            })
        
        return jsonify({'songs': formatted_songs, 'query': query}), 200
    
    @music_bp.route('/recommendations', methods=['GET'])
    @token_required
    def get_recommendations():
        """Get personalized song recommendations"""
        user_id = get_current_user_id()
        emotion = request.args.get('emotion', 'happy')
        limit = int(request.args.get('limit', 15))
        
        songs = music_model.get_personalized_recommendations(user_id, emotion, limit)
        
        formatted_songs = []
        for song in songs:
            formatted_songs.append({
                'id': str(song['_id']),
                'title': song['title'],
                'artist': song['artist'],
                'movie': song['movie'],
                'youtube_id': song['youtube_id'],
                'emotion': song['emotion'],
                'duration': song['duration'],
                'thumbnail': song['thumbnail'],
                'tags': song['tags']
            })
        
        return jsonify({
            'songs': formatted_songs,
            'emotion': emotion,
            'personalized': True
        }), 200
    
    @music_bp.route('/history', methods=['POST'])
    @token_required
    def add_to_history():
        """Add song to listening history"""
        user_id = get_current_user_id()
        data = request.get_json()
        
        song_id = data.get('song_id')
        
        if not song_id:
            return jsonify({'error': 'Song ID required'}), 400
        
        music_model.add_to_listening_history(user_id, song_id)
        
        return jsonify({'message': 'Added to history'}), 200
    
    @music_bp.route('/history', methods=['GET'])
    @token_required
    def get_history():
        """Get listening history"""
        user_id = get_current_user_id()
        limit = int(request.args.get('limit', 50))
        
        history = music_model.get_listening_history(user_id, limit)
        
        formatted_history = []
        for item in history:
            if 'song' in item:
                song = item['song']
                formatted_history.append({
                    'id': str(item['_id']),
                    'song': {
                        'id': str(song['_id']),
                        'title': song['title'],
                        'artist': song['artist'],
                        'movie': song['movie'],
                        'youtube_id': song['youtube_id'],
                        'thumbnail': song['thumbnail']
                    },
                    'played_at': item['played_at'].isoformat()
                })
        
        return jsonify({'history': formatted_history}), 200
    
    return music_bp
