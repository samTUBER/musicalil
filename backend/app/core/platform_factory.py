# Platform factory for determining and using the correct music platform integration
import re
from typing import Optional, Dict, Any
from ..integrations import spotify, apple_music, youtube

class PlatformFactory:
    """Factory for determining platform from URL and getting appropriate integration"""
    
    @staticmethod
    def detect_platform_from_url(url: str) -> Optional[str]:
        """
        Detect the platform from a playlist URL
        Returns: 'spotify', 'apple_music', 'youtube', or None
        """
        url_lower = url.lower()
        
        # Spotify patterns
        if any(pattern in url_lower for pattern in [
            'spotify.com/playlist',
            'open.spotify.com/playlist'
        ]):
            return 'spotify'
        
        # Apple Music patterns
        if any(pattern in url_lower for pattern in [
            'music.apple.com/playlist',
            'music.apple.com/',
            'itunes.apple.com/playlist'
        ]):
            return 'apple_music'
        
        # YouTube patterns
        if any(pattern in url_lower for pattern in [
            'youtube.com/playlist',
            'youtu.be/',
            'music.youtube.com/playlist'
        ]):
            return 'youtube'
        
        return None
    
    @staticmethod
    def get_platform_module(platform: str):
        """
        Get the appropriate platform integration module
        """
        platform_modules = {
            'spotify': spotify,
            'apple_music': apple_music,
            'youtube': youtube
        }
        
        if platform not in platform_modules:
            raise ValueError(f"Unsupported platform: {platform}")
        
        return platform_modules[platform]
    
    @staticmethod
    async def fetch_playlist_tracks(url: str) -> Dict[str, Any]:
        """
        Fetch tracks from a playlist URL, automatically detecting the platform
        Returns: dict with 'tracks' list and 'platform' string
        """
        platform = PlatformFactory.detect_platform_from_url(url)
        
        if not platform:
            raise ValueError(f"Could not detect platform from URL: {url}")
        
        module = PlatformFactory.get_platform_module(platform)
        
        try:
            tracks = await module.fetch_playlist_tracks(url)
            return {
                'tracks': tracks,
                'platform': platform,
                'url': url
            }
        except Exception as e:
            raise Exception(f"Failed to fetch playlist from {platform}: {str(e)}")
    
    @staticmethod
    def search_track_on_platform(platform: str, title: str, artist: str, duration_ms: int) -> Optional[Dict]:
        """
        Search for a track on a specific platform
        """
        module = PlatformFactory.get_platform_module(platform)
        return module.search_track_exact(title, artist, duration_ms)
    
    @staticmethod
    def create_playlist_on_platform(platform: str, user_token: str, name: str, tracks: list, description: str = "") -> Dict:
        """
        Create a playlist on a specific platform
        """
        module = PlatformFactory.get_platform_module(platform)
        return module.create_playlist(user_token, name, tracks, description)
