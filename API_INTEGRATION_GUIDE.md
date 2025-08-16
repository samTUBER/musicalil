# API Integration Guide for musicalil

This guide explains how to set up the real API integrations for Spotify, Apple Music, and YouTube to enable actual playlist transfers.

## Overview

The application now supports both mock and real API integrations:

- **Mock Mode**: Uses simulated data for development and testing
- **Real Mode**: Uses actual music platform APIs for real playlist transfers

## Environment Setup

Copy the template from `backend/env_template.txt` to `backend/.env` and fill in your API credentials:

```bash
cp backend/env_template.txt backend/.env
```

## Platform-Specific Setup

### 1. Spotify API Setup

**Required Environment Variables:**

- `SPOTIFY_CLIENT_ID`
- `SPOTIFY_CLIENT_SECRET`

**Setup Steps:**

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Get your Client ID and Client Secret
4. Add your redirect URI (e.g., `http://localhost:3000/account`)
5. Add these to your `.env` file

**Features:**

- ✅ Playlist fetching from Spotify URLs
- ✅ Track searching with exact matching
- ✅ Playlist creation (requires user OAuth token)

### 2. YouTube Data API Setup

**Required Environment Variables:**

- `YOUTUBE_API_KEY`

**Setup Steps:**

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable YouTube Data API v3
4. Create credentials (API Key)
5. Add the API key to your `.env` file

**Features:**

- ✅ Playlist fetching from YouTube URLs
- ✅ Track searching with exact matching
- ⚠️ Playlist creation (requires OAuth2 implementation)

**Note:** YouTube API has daily quotas. Monitor usage in Google Cloud Console.

### 3. Apple Music API Setup

**Required Environment Variables:**

- `APPLE_MUSIC_DEVELOPER_TOKEN` (simpler option)
- OR `APPLE_MUSIC_TEAM_ID`, `APPLE_MUSIC_KEY_ID`, `APPLE_MUSIC_PRIVATE_KEY_PATH` (JWT option)

**Setup Steps:**

**Option A: Developer Token (Easier)**

1. Go to [Apple Developer](https://developer.apple.com/)
2. Join Apple Developer Program ($99/year)
3. Create a MusicKit app
4. Get your developer token
5. Add to your `.env` file

**Option B: JWT Authentication (Production)**

1. Create a MusicKit app in Apple Developer
2. Generate a private key (.p8 file)
3. Note your Team ID and Key ID
4. Add all credentials to your `.env` file

**Features:**

- ✅ Playlist fetching from Apple Music URLs
- ✅ Track searching with exact matching
- ⚠️ Playlist creation (requires MusicKit JS or server-to-server auth)

## Usage

### API Endpoint

The transfer endpoint now accepts a `use_real_apis` parameter:

```json
{
  "source_url": "https://open.spotify.com/playlist/...",
  "target_platform": "spotify",
  "use_real_apis": true
}
```

### Platform Detection

The system automatically detects the platform from the URL:

- **Spotify**: `spotify.com/playlist/`, `open.spotify.com/playlist/`
- **Apple Music**: `music.apple.com/playlist/`, `itunes.apple.com/playlist/`
- **YouTube**: `youtube.com/playlist/`, `music.youtube.com/playlist/`

### Error Handling

If real API calls fail, the system automatically falls back to mock data for development purposes.

## Testing

### Test URLs

Use these public playlist URLs for testing:

**Spotify:**

- `https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M` (Today's Top Hits)

**Apple Music:**

- `https://music.apple.com/us/playlist/todays-hits/pl.f4d106fed2bd41149aaacabb233eb5eb`

**YouTube:**

- `https://www.youtube.com/playlist?list=PLFgquLnL59alCl_2TQvOiD5Vgm1hCaGSI` (Top Hits)

### Development Mode

For development without API keys, set `use_real_apis: false`:

```json
{
  "source_url": "https://example.com/playlist",
  "target_platform": "spotify",
  "use_real_apis": false
}
```

## Troubleshooting

### Common Issues

1. **"Spotify credentials not configured"**

   - Check that `SPOTIFY_CLIENT_ID` and `SPOTIFY_CLIENT_SECRET` are set
   - Verify credentials in Spotify Developer Dashboard

2. **"YouTube API quota exceeded"**

   - Check your quota usage in Google Cloud Console
   - Consider upgrading your quota or implementing caching

3. **"Apple Music authentication failed"**

   - Verify your developer token is valid
   - Check that your Apple Developer account is active

4. **"Could not detect platform from URL"**
   - Ensure the URL is a valid playlist URL from supported platforms
   - Check URL format matches expected patterns

### Rate Limiting

- **Spotify**: 25 requests per second
- **YouTube**: 10,000 units per day (varies by operation)
- **Apple Music**: No documented limits, but implement reasonable delays

### Fallback Behavior

If any API call fails:

1. System logs the error
2. Falls back to mock data
3. Continues with the transfer process
4. Returns results with mock data

## Security Considerations

1. **Never commit API keys to version control**
2. **Use environment variables for all credentials**
3. **Implement proper OAuth flows for user tokens**
4. **Monitor API usage and implement rate limiting**
5. **Validate all URLs before processing**

## Next Steps

1. **Set up your API credentials** following the platform-specific guides
2. **Test with public playlists** to verify integration
3. **Implement user OAuth flows** for playlist creation
4. **Add caching** to reduce API calls
5. **Monitor usage** and implement proper error handling

## Support

For platform-specific issues:

- **Spotify**: [Spotify Web API Documentation](https://developer.spotify.com/documentation/web-api/)
- **YouTube**: [YouTube Data API Documentation](https://developers.google.com/youtube/v3)
- **Apple Music**: [MusicKit Documentation](https://developer.apple.com/musickit/)
