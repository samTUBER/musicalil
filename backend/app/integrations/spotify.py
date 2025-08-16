
# Spotify integration with real API functionality
import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from typing import List, Dict, Optional
import re

# Initialize Spotify client with credentials
def get_spotify_client():
    """Get Spotify client with credentials from environment variables"""
    client_id = os.getenv('SPOTIFY_CLIENT_ID')
    client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
    
    if not client_id or not client_secret:
        raise ValueError("Spotify credentials not configured. Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET")
    
    return spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials(
        client_id=client_id,
        client_secret=client_secret
    ))

def extract_playlist_id_from_url(url: str) -> Optional[str]:
    """Extract playlist ID from Spotify URL"""
    patterns = [
        r'spotify\.com/playlist/([a-zA-Z0-9]+)',
        r'spotify\.com/user/[^/]+/playlist/([a-zA-Z0-9]+)',
        r'open\.spotify\.com/playlist/([a-zA-Z0-9]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

async def fetch_playlist_tracks(playlist_url: str) -> List[Dict]:
    """
    Fetch tracks from a Spotify playlist URL
    Returns list of dicts with: title, artist, duration_ms, spotify_id
    """
    try:
        sp = get_spotify_client()
        playlist_id = extract_playlist_id_from_url(playlist_url)
        
        if not playlist_id:
            raise ValueError("Invalid Spotify playlist URL")
        
        # Get playlist tracks
        results = sp.playlist_tracks(playlist_id, limit=100)
        tracks = []
        
        for item in results['items']:
            track = item['track']
            if track:  # Skip null tracks
                # Get primary artist
                artist = track['artists'][0]['name'] if track['artists'] else 'Unknown Artist'
                
                tracks.append({
                    'title': track['name'],
                    'artist': artist,
                    'duration_ms': track['duration_ms'],
                    'spotify_id': track['id'],
                    'album': track['album']['name'] if track['album'] else None,
                    'isrc': track.get('external_ids', {}).get('isrc')
                })
        
        # Handle pagination if playlist has more than 100 tracks
        while results['next']:
            results = sp.next(results)
            for item in results['items']:
                track = item['track']
                if track:
                    artist = track['artists'][0]['name'] if track['artists'] else 'Unknown Artist'
                    tracks.append({
                        'title': track['name'],
                        'artist': artist,
                        'duration_ms': track['duration_ms'],
                        'spotify_id': track['id'],
                        'album': track['album']['name'] if track['album'] else None,
                        'isrc': track.get('external_ids', {}).get('isrc')
                    })
        
        return tracks
        
    except Exception as e:
        raise Exception(f"Failed to fetch Spotify playlist: {str(e)}")

def search_track_exact(title: str, artist: str, duration_ms: int, tolerance_ms: int = 2000) -> Optional[Dict]:
    """
    Search for exact track match on Spotify
    Returns track dict if found, None otherwise
    """
    try:
        sp = get_spotify_client()
        
        # Search query combining title and artist
        query = f"track:{title} artist:{artist}"
        results = sp.search(q=query, type='track', limit=10)
        
        for track in results['tracks']['items']:
            # Check if duration matches within tolerance
            if abs(track['duration_ms'] - duration_ms) <= tolerance_ms:
                # Additional verification: check if title and artist are very similar
                track_title = track['name'].lower()
                track_artist = track['artists'][0]['name'].lower() if track['artists'] else ''
                
                if (track_title == title.lower() and 
                    track_artist == artist.lower()):
                    return {
                        'title': track['name'],
                        'artist': track['artists'][0]['name'],
                        'duration_ms': track['duration_ms'],
                        'spotify_id': track['id'],
                        'album': track['album']['name'] if track['album'] else None,
                        'isrc': track.get('external_ids', {}).get('isrc')
                    }
        
        return None
        
    except Exception as e:
        print(f"Error searching Spotify track: {str(e)}")
        return None

def create_playlist(user_token: str, name: str, tracks: List[Dict], description: str = "") -> Dict:
    """
    Create a new playlist on Spotify using user token
    Returns playlist info with external URL
    """
    try:
        # Create Spotify client with user token
        sp = spotipy.Spotify(auth=user_token)
        
        # Get current user
        user = sp.current_user()
        
        # Create playlist
        playlist = sp.user_playlist_create(
            user=user['id'],
            name=name,
            description=description,
            public=True
        )
        
        # Add tracks to playlist
        track_uris = [f"spotify:track:{track['spotify_id']}" for track in tracks if track.get('spotify_id')]
        
        if track_uris:
            # Spotify API has a limit of 100 tracks per request
            for i in range(0, len(track_uris), 100):
                batch = track_uris[i:i+100]
                sp.playlist_add_items(playlist['id'], batch)
        
        return {
            'external_url': playlist['external_urls']['spotify'],
            'playlist_id': playlist['id'],
            'name': playlist['name']
        }
        
    except Exception as e:
        raise Exception(f"Failed to create Spotify playlist: {str(e)}")

# Legacy mock functions for backward compatibility
def search_track_exact_mock(title, artist, duration_ms):
    # Real implementation: search Spotify API
    # Here we simulate nothing found except Song A
    if title.lower() == 'song a':
        return {'title': title, 'artist': artist, 'duration_ms': duration_ms, 'spotify_id': 'mock_spotify_id'}
    return None

def create_playlist_mock(user_token, name, tracks):
    # Use user_token to create playlist via Spotify API
    return {'external_url': 'https://open.spotify.com/playlist/mock_playlist'}
