from flask import Blueprint, request, jsonify
from utils.auth import token_required
from utils.spotify_integration import SpotifyIntegration

spotify_bp = Blueprint('spotify', __name__)
spotify = SpotifyIntegration()

def init_spotify_routes():
    
    @spotify_bp.route('/playlists', methods=['GET'])
    @token_required
    def get_playlists():
        """Get wellness playlists"""
        mood = request.args.get('mood')
        playlists = spotify.search_wellness_playlists(mood)
        
        return jsonify({
            'playlists': playlists,
            'spotify_enabled': spotify.enabled
        }), 200
    
    @spotify_bp.route('/playlists/<playlist_id>/tracks', methods=['GET'])
    @token_required
    def get_playlist_tracks(playlist_id):
        """Get tracks from a playlist"""
        limit = int(request.args.get('limit', 20))
        tracks = spotify.get_playlist_tracks(playlist_id, limit)
        
        return jsonify({'tracks': tracks}), 200
    
    @spotify_bp.route('/recommendations', methods=['GET'])
    @token_required
    def get_recommendations():
        """Get music recommendations by mood"""
        mood = request.args.get('mood', 'calm')
        recommendations = spotify.get_recommendations_by_mood(mood)
        
        return jsonify({'recommendations': recommendations}), 200
    
    @spotify_bp.route('/curated', methods=['GET'])
    @token_required
    def get_curated():
        """Get curated wellness playlists"""
        playlists = spotify.get_curated_playlists()
        
        return jsonify({'playlists': playlists}), 200
    
    return spotify_bp
