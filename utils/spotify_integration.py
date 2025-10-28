import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

class SpotifyIntegration:
    def __init__(self):
        client_id = os.getenv('SPOTIFY_CLIENT_ID')
        client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        
        if client_id and client_secret and client_id != 'your-spotify-client-id':
            try:
                auth_manager = SpotifyClientCredentials(
                    client_id=client_id,
                    client_secret=client_secret
                )
                self.sp = spotipy.Spotify(auth_manager=auth_manager)
                self.enabled = True
            except:
                self.sp = None
                self.enabled = False
        else:
            self.sp = None
            self.enabled = False
        
        # Curated wellness playlists (Spotify URIs)
        self.wellness_playlists = {
            'meditation': {
                'name': 'Peaceful Meditation',
                'description': 'Calming music for meditation and mindfulness',
                'mood': 'calm',
                'fallback_tracks': [
                    {'name': 'Weightless', 'artist': 'Marconi Union'},
                    {'name': 'Clair de Lune', 'artist': 'Claude Debussy'},
                ]
            },
            'motivation': {
                'name': 'Motivation & Energy',
                'description': 'Uplifting songs to boost your mood',
                'mood': 'energetic',
                'fallback_tracks': [
                    {'name': 'Happy', 'artist': 'Pharrell Williams'},
                    {'name': 'Don\'t Stop Me Now', 'artist': 'Queen'},
                ]
            },
            'relaxation': {
                'name': 'Deep Relaxation',
                'description': 'Soothing sounds for stress relief',
                'mood': 'relaxed',
                'fallback_tracks': [
                    {'name': 'River Flows in You', 'artist': 'Yiruma'},
                    {'name': 'Gymnopédie No. 1', 'artist': 'Erik Satie'},
                ]
            },
            'sleep': {
                'name': 'Sleep & Rest',
                'description': 'Gentle music for better sleep',
                'mood': 'sleepy',
                'fallback_tracks': [
                    {'name': 'Nocturne in E-flat major', 'artist': 'Chopin'},
                    {'name': 'Moonlight Sonata', 'artist': 'Beethoven'},
                ]
            },
            'focus': {
                'name': 'Focus & Concentration',
                'description': 'Music to help you concentrate',
                'mood': 'focused',
                'fallback_tracks': [
                    {'name': 'Lofi Hip Hop', 'artist': 'Various Artists'},
                    {'name': 'Study Music', 'artist': 'Various Artists'},
                ]
            },
            'healing': {
                'name': 'Emotional Healing',
                'description': 'Music for processing emotions',
                'mood': 'healing',
                'fallback_tracks': [
                    {'name': 'Fix You', 'artist': 'Coldplay'},
                    {'name': 'The Scientist', 'artist': 'Coldplay'},
                ]
            }
        }
    
    def search_wellness_playlists(self, mood=None):
        """Search for wellness playlists"""
        if not self.enabled:
            return self._get_fallback_playlists(mood)
        
        try:
            search_queries = {
                'calm': 'meditation calm peaceful',
                'happy': 'happy uplifting positive',
                'sad': 'healing emotional comfort',
                'anxious': 'anxiety relief calming',
                'energetic': 'motivation energy workout',
                'focused': 'focus concentration study'
            }
            
            query = search_queries.get(mood, 'wellness mental health')
            
            results = self.sp.search(q=query, type='playlist', limit=10)
            
            playlists = []
            for playlist in results['playlists']['items']:
                playlists.append({
                    'id': playlist['id'],
                    'name': playlist['name'],
                    'description': playlist['description'],
                    'url': playlist['external_urls']['spotify'],
                    'image': playlist['images'][0]['url'] if playlist['images'] else None,
                    'tracks_total': playlist['tracks']['total']
                })
            
            return playlists
            
        except Exception as e:
            print(f"Spotify Error: {e}")
            return self._get_fallback_playlists(mood)
    
    def get_playlist_tracks(self, playlist_id, limit=20):
        """Get tracks from a playlist"""
        if not self.enabled:
            return []
        
        try:
            results = self.sp.playlist_tracks(playlist_id, limit=limit)
            
            tracks = []
            for item in results['items']:
                track = item['track']
                if track:
                    tracks.append({
                        'name': track['name'],
                        'artist': ', '.join([artist['name'] for artist in track['artists']]),
                        'album': track['album']['name'],
                        'duration_ms': track['duration_ms'],
                        'url': track['external_urls']['spotify'],
                        'preview_url': track['preview_url']
                    })
            
            return tracks
            
        except Exception as e:
            print(f"Spotify Error: {e}")
            return []
    
    def get_recommendations_by_mood(self, mood):
        """Get track recommendations based on mood"""
        if not self.enabled:
            return self._get_fallback_playlists(mood)
        
        try:
            # Mood to audio features mapping
            mood_features = {
                'happy': {'valence': 0.8, 'energy': 0.7, 'tempo': 120},
                'sad': {'valence': 0.2, 'energy': 0.3, 'tempo': 80},
                'calm': {'valence': 0.5, 'energy': 0.3, 'tempo': 70},
                'energetic': {'valence': 0.7, 'energy': 0.9, 'tempo': 140},
                'anxious': {'valence': 0.4, 'energy': 0.2, 'tempo': 60}
            }
            
            features = mood_features.get(mood, {'valence': 0.5, 'energy': 0.5, 'tempo': 100})
            
            # Get seed tracks (popular wellness tracks)
            seed_tracks = ['3TVXtAsR1Inumwj472S9r4']  # "Weightless" by Marconi Union
            
            recommendations = self.sp.recommendations(
                seed_tracks=seed_tracks,
                limit=20,
                target_valence=features['valence'],
                target_energy=features['energy'],
                target_tempo=features['tempo']
            )
            
            tracks = []
            for track in recommendations['tracks']:
                tracks.append({
                    'name': track['name'],
                    'artist': ', '.join([artist['name'] for artist in track['artists']]),
                    'url': track['external_urls']['spotify'],
                    'preview_url': track['preview_url']
                })
            
            return tracks
            
        except Exception as e:
            print(f"Spotify Error: {e}")
            return self._get_fallback_playlists(mood)
    
    def _get_fallback_playlists(self, mood=None):
        """Get fallback playlists when Spotify is not available"""
        if mood and mood in self.wellness_playlists:
            return [self.wellness_playlists[mood]]
        
        return list(self.wellness_playlists.values())
    
    def get_curated_playlists(self):
        """Get all curated wellness playlists"""
        playlists = []
        
        for key, playlist in self.wellness_playlists.items():
            playlists.append({
                'id': key,
                'name': playlist['name'],
                'description': playlist['description'],
                'mood': playlist['mood'],
                'tracks': playlist['fallback_tracks']
            })
        
        return playlists
