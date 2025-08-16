
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
import os, urllib.parse
router = APIRouter()

# NOTE: These routes are stubs to show flow. Implement secure token storage and exchanges in production.

@router.get('/spotify/login')
async def spotify_login(redirect_uri: str = None):
    client_id = os.getenv('SPOTIFY_CLIENT_ID')
    if not client_id:
        raise HTTPException(status_code=500, detail='SPOTIFY_CLIENT_ID not configured (mock mode)')
    params = {
        'response_type': 'code',
        'client_id': client_id,
        'scope': 'playlist-modify-public playlist-modify-private',
        'redirect_uri': redirect_uri or 'http://localhost:3000/account'
    }
    url = 'https://accounts.spotify.com/authorize?' + urllib.parse.urlencode(params)
    return RedirectResponse(url)

@router.get('/spotify/callback')
async def spotify_callback(code: str = None):
    # In real app exchange code for tokens and store them linked to user in Supabase
    # Here we return a stub token
    return JSONResponse({'access_token': 'mock_spotify_access', 'refresh_token': 'mock_spotify_refresh', 'scope': 'playlist-modify-public'})

@router.get('/youtube/login')
async def youtube_login():
    # For simplicity we will not implement full OAuth flow here; frontend can open google oauth directly
    return {'status': 'ok'}

@router.get('/apple/login')
async def apple_login():
    # Apple Music user token flow requires MusicKit JS; this is a placeholder
    return {'status': 'ok'}
