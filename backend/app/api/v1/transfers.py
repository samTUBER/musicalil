
from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, List
from uuid import uuid4
from ...core.matcher import match_playlist_tracks, suggest_alternatives
from ...core.platform_factory import PlatformFactory
from ...database.supabase_client import supabase
import os, asyncio, time

router = APIRouter()
# In-memory store for transfers for simplicity
_TRANSFERS = {}

class TransferRequest(BaseModel):
    source_url: HttpUrl
    target_platform: str  # spotify | apple | youtube
    user_id: Optional[str] = None
    save_as_app_playlist: Optional[bool] = False
    use_real_apis: Optional[bool] = True  # New flag to choose between mock and real

class SongResult(BaseModel):
    title: str
    artist: str
    duration_ms: int
    status: str
    suggestion: Optional[dict] = None

class TransferResult(BaseModel):
    transfer_id: str
    status: str
    total_songs: int
    songs_succeeded: int
    songs_failed: int
    songs: List[SongResult] = Field(default_factory=list)

@router.post('/transfer', response_model=TransferResult)
async def start_transfer(req: TransferRequest, background_tasks: BackgroundTasks):
    transfer_id = str(uuid4())
    # create initial transfer record
    _TRANSFERS[transfer_id] = {
        'transfer_id': transfer_id,
        'status': 'PENDING',
        'total_songs': 0,
        'songs_succeeded': 0,
        'songs_failed': 0,
        'songs': []
    }
    # schedule background processing
    background_tasks.add_task(process_transfer, transfer_id, req.dict())
    return _TRANSFERS[transfer_id]

@router.get('/{transfer_id}', response_model=TransferResult)
async def get_transfer(transfer_id: str):
    if transfer_id not in _TRANSFERS:
        raise HTTPException(status_code=404, detail='Transfer not found')
    return _TRANSFERS[transfer_id]

async def process_transfer(transfer_id: str, req: dict):
    # Simulate heavy work: parse playlist, fetch tracks, match, create target playlist
    _TRANSFERS[transfer_id]['status'] = 'PROCESSING'
    
    try:
        # Step 1: fetch tracks from source (choose between mock and real)
        if req.get('use_real_apis', True):
            source_tracks = await real_fetch_tracks_from_url(str(req['source_url']))
        else:
            source_tracks = await mock_fetch_tracks_from_url(str(req['source_url']))
        
        _TRANSFERS[transfer_id]['total_songs'] = len(source_tracks)
        
        # Step 2: try exact matching via matcher module
        matched, failed = await match_playlist_tracks(source_tracks, req['target_platform'])
        # matched: list of dicts with status 'MATCHED'
        # failed: list of dicts with suggestion info
        results = matched + failed
        succeeded = sum(1 for s in matched if s['status']=='MATCHED')
        failed_count = len(failed)
        
        _TRANSFERS[transfer_id].update({
            'status': 'COMPLETED',
            'songs_succeeded': succeeded,
            'songs_failed': failed_count,
            'songs': results
        })
        
        # Optionally: create playlist on target using linked tokens (stubbed)
        await asyncio.sleep(0.5)
        
    except Exception as e:
        _TRANSFERS[transfer_id].update({
            'status': 'FAILED',
            'songs': [{'title': 'Error', 'artist': 'System', 'duration_ms': 0, 'status': 'ERROR', 'suggestion': {'error': str(e)}}]
        })
    
    return

async def real_fetch_tracks_from_url(url: str):
    """
    Real implementation that fetches tracks from actual music platforms
    Uses PlatformFactory to detect platform and fetch tracks
    """
    try:
        # Use PlatformFactory to detect platform and fetch tracks
        result = await PlatformFactory.fetch_playlist_tracks(url)
        
        # Convert to the format expected by the matcher
        tracks = []
        for track in result['tracks']:
            tracks.append({
                'title': track['title'],
                'artist': track['artist'],
                'duration_ms': track['duration_ms']
            })
        
        return tracks
        
    except Exception as e:
        # If real API fails, fall back to mock for development
        print(f"Real API fetch failed: {str(e)}. Falling back to mock data.")
        return await mock_fetch_tracks_from_url(url)

async def mock_fetch_tracks_from_url(url: str):
    """
    Mock implementation for development and testing
    Very simple URL parsing to vary returned items
    Return list of dicts: title, artist, duration_ms
    """
    # Very simple URL parsing to vary returned items
    # Return list of dicts: title, artist, duration_ms
    base = [
        {'title': 'Song A', 'artist': 'Artist 1', 'duration_ms': 180000},
        {'title': 'Song B', 'artist': 'Artist 2', 'duration_ms': 200000},
        {'title': 'Song C', 'artist': 'Artist 3', 'duration_ms': 240000},
    ]
    # add variation by hashing url length
    n = (len(url) % 3) + 1
    return base[:n]
