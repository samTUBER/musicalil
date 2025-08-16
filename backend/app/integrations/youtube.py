
# YouTube integration with real API functionality
import os
import re
from typing import List, Dict, Optional
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def get_youtube_client():
    """Get YouTube client with API key from environment variables"""
    api_key = os.getenv('YOUTUBE_API_KEY')
    
    if not api_key:
        raise ValueError("YouTube API key not configured. Set YOUTUBE_API_KEY")
    
    return build('youtube', 'v3', developerKey=api_key)

def extract_playlist_id_from_url(url: str) -> Optional[str]:
    """Extract playlist ID from YouTube URL"""
    patterns = [
        r'youtube\.com/playlist\?list=([a-zA-Z0-9_-]+)',
        r'youtube\.com/watch\?.*list=([a-zA-Z0-9_-]+)',
        r'youtu\.be/.*\?list=([a-zA-Z0-9_-]+)',
        r'music\.youtube\.com/playlist\?list=([a-zA-Z0-9_-]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

async def fetch_playlist_tracks(playlist_url: str) -> List[Dict]:
    """
    Fetch tracks from a YouTube playlist URL
    Returns list of dicts with: title, artist, duration_ms, youtube_id
    """
    try:
        youtube = get_youtube_client()
        playlist_id = extract_playlist_id_from_url(playlist_url)
        
        if not playlist_id:
            raise ValueError("Invalid YouTube playlist URL")
        
        tracks = []
        next_page_token = None
        
        while True:
            # Get playlist items
            playlist_response = youtube.playlistItems().list(
                part='snippet,contentDetails',
                playlistId=playlist_id,
                maxResults=50,
                pageToken=next_page_token
            ).execute()
            
            video_ids = [item['contentDetails']['videoId'] for item in playlist_response['items']]
            
            if video_ids:
                # Get video details including duration
                video_response = youtube.videos().list(
                    part='snippet,contentDetails',
                    id=','.join(video_ids)
                ).execute()
                
                for video in video_response['items']:
                    # Parse duration (YouTube returns ISO 8601 duration)
                    duration_str = video['contentDetails']['duration']
                    duration_ms = parse_youtube_duration(duration_str)
                    
                    # Extract artist from title (YouTube often has "Artist - Title" format)
                    title = video['snippet']['title']
                    artist = extract_artist_from_title(title)
                    
                    tracks.append({
                        'title': title,
                        'artist': artist,
                        'duration_ms': duration_ms,
                        'youtube_id': video['id'],
                        'channel': video['snippet']['channelTitle'],
                        'published_at': video['snippet']['publishedAt']
                    })
            
            next_page_token = playlist_response.get('nextPageToken')
            if not next_page_token:
                break
        
        return tracks
        
    except HttpError as e:
        if e.resp.status == 403:
            raise Exception("YouTube API quota exceeded or access denied")
        else:
            raise Exception(f"YouTube API error: {str(e)}")
    except Exception as e:
        raise Exception(f"Failed to fetch YouTube playlist: {str(e)}")

def parse_youtube_duration(duration_str: str) -> int:
    """Parse YouTube ISO 8601 duration to milliseconds"""
    import re
    
    # Parse PT1M30S format to milliseconds
    match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration_str)
    if not match:
        return 0
    
    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)
    
    return (hours * 3600 + minutes * 60 + seconds) * 1000

def extract_artist_from_title(title: str) -> str:
    """Extract artist name from YouTube video title"""
    # Common patterns: "Artist - Title", "Artist: Title", "Artist ft. Other - Title"
    patterns = [
        r'^([^-:]+?)\s*[-:]\s*(.+)$',
        r'^([^-:]+?)\s+ft\.\s+[^-:]+?\s*[-:]\s*(.+)$',
        r'^([^-:]+?)\s+feat\.\s+[^-:]+?\s*[-:]\s*(.+)$'
    ]
    
    for pattern in patterns:
        match = re.match(pattern, title, re.IGNORECASE)
        if match:
            return match.group(1).strip()
    
    # If no pattern matches, return the full title as artist
    return title

def search_track_exact(title: str, artist: str, duration_ms: int, tolerance_ms: int = 2000) -> Optional[Dict]:
    """
    Search for exact track match on YouTube
    Returns track dict if found, None otherwise
    """
    try:
        youtube = get_youtube_client()
        
        # Search query combining title and artist
        query = f"{title} {artist} official"
        search_response = youtube.search().list(
            q=query,
            part='snippet',
            maxResults=10,
            type='video',
            videoCategoryId='10'  # Music category
        ).execute()
        
        video_ids = [item['id']['videoId'] for item in search_response['items']]
        
        if video_ids:
            # Get video details including duration
            video_response = youtube.videos().list(
                part='snippet,contentDetails',
                id=','.join(video_ids)
            ).execute()
            
            for video in video_response['items']:
                duration_str = video['contentDetails']['duration']
                video_duration_ms = parse_youtube_duration(duration_str)
                
                # Check if duration matches within tolerance
                if abs(video_duration_ms - duration_ms) <= tolerance_ms:
                    video_title = video['snippet']['title'].lower()
                    video_artist = extract_artist_from_title(video['snippet']['title']).lower()
                    
                    # Check if title and artist match
                    if (title.lower() in video_title and 
                        artist.lower() in video_artist):
                        return {
                            'title': video['snippet']['title'],
                            'artist': extract_artist_from_title(video['snippet']['title']),
                            'duration_ms': video_duration_ms,
                            'youtube_id': video['id'],
                            'channel': video['snippet']['channelTitle']
                        }
        
        return None
        
    except Exception as e:
        print(f"Error searching YouTube track: {str(e)}")
        return None

def create_playlist(user_token: str, name: str, tracks: List[Dict], description: str = "") -> Dict:
    """
    Create a new playlist on YouTube using user token
    Note: This requires OAuth2 authentication and is more complex
    Returns playlist info with external URL
    """
    try:
        # This would require OAuth2 implementation for user authentication
        # For now, return a mock response
        # TODO: Implement full OAuth2 flow for YouTube playlist creation
        
        return {
            'external_url': f'https://music.youtube.com/playlist?list=mock_playlist_{name.lower().replace(" ", "_")}',
            'playlist_id': f'mock_playlist_{name.lower().replace(" ", "_")}',
            'name': name
        }
        
    except Exception as e:
        raise Exception(f"Failed to create YouTube playlist: {str(e)}")

# Legacy mock functions for backward compatibility
def search_track_exact_mock(title, artist, duration_ms):
    if title.lower() == 'song a':
        return {'title': title, 'artist': artist, 'duration_ms': duration_ms, 'youtube_id': 'mock_youtube_id'}
    return None

def create_playlist_mock(user_token, name, tracks):
    return {'external_url': 'https://music.youtube.com/playlist?list=mock'}
