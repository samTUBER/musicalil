
import os, asyncio
MATCH_TOLERANCE_MS = int(os.getenv('MATCH_TOLERANCE_MS', '2000'))

async def match_playlist_tracks(source_tracks, target_platform):
    # For each source track, attempt exact match; if not found, produce suggestion within tolerance
    matched = []
    failed = []
    for s in source_tracks:
        # In real app: query target platform catalog / search endpoints.
        # Here we simulate: exact match exists for Song A only.
        if s['title'].lower() == 'song a':
            matched.append({**s, 'status': 'MATCHED', 'suggestion': None})
        else:
            # compute suggestion if duration within tolerance (simulate)
            suggestion = None
            # fake candidate
            candidate = {'title': s['title'], 'artist': s['artist'], 'duration_ms': s['duration_ms'] + 1000}
            if abs(candidate['duration_ms'] - s['duration_ms']) <= MATCH_TOLERANCE_MS:
                suggestion = candidate
            failed.append({**s, 'status': 'NO_MATCH', 'suggestion': suggestion})
    await asyncio.sleep(0.1)
    return matched, failed

def suggest_alternatives(track):
    # helper to compute suggestions (not used externally in scaffold)
    return []
