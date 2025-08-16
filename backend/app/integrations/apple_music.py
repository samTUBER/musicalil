
# Apple Music integration with real API functionality
import os
import re
import jwt
import time
import httpx
from typing import List, Dict, Optional

def get_apple_music_token() -> str:
    """Generate JWT token for Apple Music API"""
    # Apple Music requires a JWT token signed with your private key
    # This is a simplified version - you'll need to set up proper JWT signing
    
    # For development, you can use a developer token from Apple
    developer_token = os.getenv('APPLE_MUSIC_DEVELOPER_TOKEN')
    
    if developer_token:
        return developer_token
    
    # If no developer token, create a JWT (requires proper setup)
    team_id = os.getenv('APPLE_MUSIC_TEAM_ID')
    key_id = os.getenv('APPLE_MUSIC_KEY_ID')
    private_key_path = os.getenv('APPLE_MUSIC_PRIVATE_KEY_PATH')
    
    if not all([team_id, key_id, private_key_path]):
        raise ValueError("Apple Music credentials not configured. Set APPLE_MUSIC_DEVELOPER_TOKEN or APPLE_MUSIC_TEAM_ID, APPLE_MUSIC_KEY_ID, and APPLE_MUSIC_PRIVATE_KEY_PATH")
    
    # Read private key
    with open(private_key_path, 'r') as f:
        private_key = f.read()
    
    # Create JWT token
    headers = {
        'kid': key_id,
        'alg': 'ES256'
    }
    
    payload = {
        'iss': team_id,
        'iat': int(time.time()),
        'exp': int(time.time()) + 3600  # 1 hour expiration
    }
    
    token = jwt.encode(payload, private_key, algorithm='ES256', headers=headers)
    return token

def extract_playlist_id_from_url(url: str) -> Optional[str]:
    """Extract playlist ID from Apple Music URL"""
    patterns = [
        r'music\.apple\.com/[^/]+/playlist/[^/]+/(\d+)',
        r'music\.apple\.com/playlist/[^/]+/(\d+)',
        r'music\.apple\.com/[^/]+/playlist/(\d+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

async def fetch_playlist_tracks(playlist_url: str) -> List[Dict]:
    """
    Fetch tracks from an Apple Music playlist URL
    Returns list of dicts with: title, artist, duration_ms, apple_music_id
    """
    try:
        token = get_apple_music_token()
        playlist_id = extract_playlist_id_from_url(playlist_url)
        
        if not playlist_id:
            raise ValueError("Invalid Apple Music playlist URL")
        
        # Apple Music API endpoint
        url = f"https://api.music.apple.com/v1/catalog/us/playlists/{playlist_id}"
        
        headers = {
            'Authorization': f'Bearer {token}',
            'User-Agent': 'musicalil/1.0'
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            
            data = response.json()
            
            if 'data' not in data or not data['data']:
                raise Exception("Playlist not found or empty")
            
            playlist = data['data'][0]
            tracks = []
            
            # Get tracks from playlist
            if 'relationships' in playlist and 'tracks' in playlist['relationships']:
                for track_data in playlist['relationships']['tracks']['data']:
                    # Get detailed track info
                    track_id = track_data['id']
                    track_url = f"https://api.music.apple.com/v1/catalog/us/songs/{track_id}"
                    
                    track_response = await client.get(track_url, headers=headers)
                    track_response.raise_for_status()
                    
                    track_info = track_response.json()['data'][0]
                    attributes = track_info['attributes']
                    
                    # Get primary artist
                    artist = attributes['artistName'] if 'artistName' in attributes else 'Unknown Artist'
                    
                    tracks.append({
                        'title': attributes['name'],
                        'artist': artist,
                        'duration_ms': int(attributes['durationInMillis']),
                        'apple_music_id': track_id,
                        'album': attributes.get('albumName'),
                        'isrc': attributes.get('isrc')
                    })
            
            return tracks
            
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            raise Exception("Apple Music authentication failed")
        elif e.response.status_code == 404:
            raise Exception("Apple Music playlist not found")
        else:
            raise Exception(f"Apple Music API error: {str(e)}")
    except Exception as e:
        raise Exception(f"Failed to fetch Apple Music playlist: {str(e)}")

def search_track_exact(title: str, artist: str, duration_ms: int, tolerance_ms: int = 2000) -> Optional[Dict]:
    """
    Search for exact track match on Apple Music
    Returns track dict if found, None otherwise
    """
    try:
        token = get_apple_music_token()
        
        # Search query
        query = f"{title} {artist}"
        encoded_query = httpx.QueryParams({'term': query, 'types': 'songs', 'limit': 10})
        
        url = f"https://api.music.apple.com/v1/catalog/us/search?{encoded_query}"
        
        headers = {
            'Authorization': f'Bearer {token}',
            'User-Agent': 'musicalil/1.0'
        }
        
        # Use synchronous request for this function
        import requests
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        
        if 'results' in data and 'songs' in data['results']:
            for track in data['results']['songs']['data']:
                attributes = track['attributes']
                track_duration_ms = int(attributes['durationInMillis'])
                
                # Check if duration matches within tolerance
                if abs(track_duration_ms - duration_ms) <= tolerance_ms:
                    track_title = attributes['name'].lower()
                    track_artist = attributes['artistName'].lower()
                    
                    # Check if title and artist match
                    if (title.lower() == track_title and 
                        artist.lower() == track_artist):
                        return {
                            'title': attributes['name'],
                            'artist': attributes['artistName'],
                            'duration_ms': track_duration_ms,
                            'apple_music_id': track['id'],
                            'album': attributes.get('albumName'),
                            'isrc': attributes.get('isrc')
                        }
        
        return None
        
    except Exception as e:
        print(f"Error searching Apple Music track: {str(e)}")
        return None

def create_playlist(user_token: str, name: str, tracks: List[Dict], description: str = "") -> Dict:
    """
    Create a new playlist on Apple Music using user token
    Note: This requires MusicKit JS or server-to-server authentication
    Returns playlist info with external URL
    """
    try:
        # Apple Music playlist creation requires MusicKit JS or server-to-server auth
        # For now, return a mock response
        # TODO: Implement full Apple Music playlist creation
        
        return {
            'external_url': f'https://music.apple.com/playlist/mock_playlist_{name.lower().replace(" ", "_")}',
            'playlist_id': f'mock_playlist_{name.lower().replace(" ", "_")}',
            'name': name
        }
        
    except Exception as e:
        raise Exception(f"Failed to create Apple Music playlist: {str(e)}")

# Legacy mock functions for backward compatibility
def search_track_exact_mock(title, artist, duration_ms):
    if title.lower() == 'song a':
        return {'title': title, 'artist': artist, 'duration_ms': duration_ms, 'apple_id': 'mock_apple_id'}
    return None

def create_playlist_mock(user_token, name, tracks):
    return {'external_url': 'https://music.apple.com/playlist/mock'}
