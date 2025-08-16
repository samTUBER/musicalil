-- musicalil Database Setup Script
-- Run this in your Supabase SQL Editor or PostgreSQL database

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- 1. Users table (extends Supabase auth.users)
CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  username TEXT UNIQUE,
  email TEXT UNIQUE,
  last_login TIMESTAMPTZ
);

-- Indexes for users
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);

-- 2. Platforms table
CREATE TABLE IF NOT EXISTS platforms (
  id INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
  name TEXT NOT NULL UNIQUE,
  display_name TEXT NOT NULL
);

-- Index for platforms
CREATE INDEX IF NOT EXISTS idx_platforms_name ON platforms(name);

-- 3. Songs table (canonical song information)
CREATE TABLE IF NOT EXISTS songs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title TEXT NOT NULL,
  artist TEXT NOT NULL,
  duration_ms INT NOT NULL,
  isrc TEXT UNIQUE,
  spotify_id TEXT UNIQUE,
  apple_music_id TEXT UNIQUE,
  youtube_id TEXT UNIQUE,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for songs
CREATE UNIQUE INDEX IF NOT EXISTS idx_songs_title_artist_duration ON songs(title, artist, duration_ms);
CREATE INDEX IF NOT EXISTS idx_songs_isrc ON songs(isrc);

-- 4. External playlists table
CREATE TABLE IF NOT EXISTS external_playlists (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  platform_id INT NOT NULL REFERENCES platforms(id),
  external_url TEXT UNIQUE NOT NULL,
  external_id TEXT UNIQUE,
  title TEXT NOT NULL,
  description TEXT,
  owner_name TEXT,
  total_songs_at_fetch INT NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  last_fetched_at TIMESTAMPTZ
);

-- Indexes for external_playlists
CREATE INDEX IF NOT EXISTS idx_external_playlists_platform_id ON external_playlists(platform_id);
CREATE INDEX IF NOT EXISTS idx_external_playlists_external_url ON external_playlists(external_url);

-- 5. App playlists table (platform-agnostic playlists)
CREATE TABLE IF NOT EXISTS app_playlists (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE SET NULL,
  title TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  is_public BOOLEAN DEFAULT FALSE
);

-- Index for app_playlists
CREATE INDEX IF NOT EXISTS idx_app_playlists_user_id ON app_playlists(user_id);

-- 6. App playlist songs junction table
CREATE TABLE IF NOT EXISTS app_playlist_songs (
  app_playlist_id UUID NOT NULL REFERENCES app_playlists(id) ON DELETE CASCADE,
  song_id UUID NOT NULL REFERENCES songs(id) ON DELETE CASCADE,
  song_order INT NOT NULL,
  added_at TIMESTAMPTZ DEFAULT NOW(),
  PRIMARY KEY (app_playlist_id, song_id)
);

-- Indexes for app_playlist_songs
CREATE INDEX IF NOT EXISTS idx_app_playlist_songs_playlist_id ON app_playlist_songs(app_playlist_id);
CREATE INDEX IF NOT EXISTS idx_app_playlist_songs_song_id ON app_playlist_songs(song_id);

-- 7. Transfers table
CREATE TABLE IF NOT EXISTS transfers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE SET NULL,
  source_external_playlist_id UUID NOT NULL REFERENCES external_playlists(id),
  destination_platform_id INT NOT NULL REFERENCES platforms(id),
  destination_external_playlist_id UUID REFERENCES external_playlists(id),
  associated_app_playlist_id UUID NOT NULL REFERENCES app_playlists(id),
  status TEXT NOT NULL DEFAULT 'PENDING',
  total_songs_attempted INT NOT NULL,
  songs_succeeded INT NOT NULL DEFAULT 0,
  songs_failed INT NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  completed_at TIMESTAMPTZ
);

-- Indexes for transfers
CREATE INDEX IF NOT EXISTS idx_transfers_user_id ON transfers(user_id);
CREATE INDEX IF NOT EXISTS idx_transfers_source_playlist_id ON transfers(source_external_playlist_id);
CREATE INDEX IF NOT EXISTS idx_transfers_destination_platform_id ON transfers(destination_platform_id);
CREATE INDEX IF NOT EXISTS idx_transfers_associated_app_playlist_id ON transfers(associated_app_playlist_id);
CREATE INDEX IF NOT EXISTS idx_transfers_created_at ON transfers(created_at DESC);

-- 8. Transfer song details table
CREATE TABLE IF NOT EXISTS transfer_song_details (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  transfer_id UUID NOT NULL REFERENCES transfers(id) ON DELETE CASCADE,
  source_song_title TEXT NOT NULL,
  source_song_artist TEXT NOT NULL,
  source_song_duration_ms INT NOT NULL,
  matched_song_id UUID REFERENCES songs(id),
  status TEXT NOT NULL,
  error_message TEXT,
  transferred_to_destination_platform BOOLEAN NOT NULL DEFAULT FALSE,
  added_to_app_playlist BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for transfer_song_details
CREATE INDEX IF NOT EXISTS idx_transfer_song_details_transfer_id ON transfer_song_details(transfer_id);
CREATE INDEX IF NOT EXISTS idx_transfer_song_details_matched_song_id ON transfer_song_details(matched_song_id);

-- 9. User tokens table (for platform authentication)
CREATE TABLE IF NOT EXISTS user_tokens (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  platform_id INT NOT NULL REFERENCES platforms(id),
  access_token TEXT NOT NULL,
  refresh_token TEXT,
  scope TEXT,
  expires_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for user_tokens
CREATE INDEX IF NOT EXISTS idx_user_tokens_user_id ON user_tokens(user_id);
CREATE INDEX IF NOT EXISTS idx_user_tokens_platform_id ON user_tokens(platform_id);

-- Insert default platforms
INSERT INTO platforms (name, display_name) VALUES
  ('spotify', 'Spotify'),
  ('apple_music', 'Apple Music'),
  ('youtube', 'YouTube Music')
ON CONFLICT (name) DO NOTHING;

-- Create RLS (Row Level Security) policies for Supabase
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE app_playlists ENABLE ROW LEVEL SECURITY;
ALTER TABLE app_playlist_songs ENABLE ROW LEVEL SECURITY;
ALTER TABLE transfers ENABLE ROW LEVEL SECURITY;
ALTER TABLE transfer_song_details ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_tokens ENABLE ROW LEVEL SECURITY;

-- RLS Policies for users
CREATE POLICY "Users can view their own profile" ON users
  FOR SELECT USING (auth.uid() = id);

CREATE POLICY "Users can update their own profile" ON users
  FOR UPDATE USING (auth.uid() = id);

-- RLS Policies for app_playlists
CREATE POLICY "Users can view their own playlists" ON app_playlists
  FOR SELECT USING (auth.uid() = user_id OR is_public = true);

CREATE POLICY "Users can insert their own playlists" ON app_playlists
  FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update their own playlists" ON app_playlists
  FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete their own playlists" ON app_playlists
  FOR DELETE USING (auth.uid() = user_id);

-- RLS Policies for app_playlist_songs
CREATE POLICY "Users can manage songs in their playlists" ON app_playlist_songs
  FOR ALL USING (
    EXISTS (
      SELECT 1 FROM app_playlists 
      WHERE app_playlists.id = app_playlist_songs.app_playlist_id 
      AND app_playlists.user_id = auth.uid()
    )
  );

-- RLS Policies for transfers
CREATE POLICY "Users can view their own transfers" ON transfers
  FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert their own transfers" ON transfers
  FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update their own transfers" ON transfers
  FOR UPDATE USING (auth.uid() = user_id);

-- RLS Policies for transfer_song_details
CREATE POLICY "Users can view details of their transfers" ON transfer_song_details
  FOR SELECT USING (
    EXISTS (
      SELECT 1 FROM transfers 
      WHERE transfers.id = transfer_song_details.transfer_id 
      AND transfers.user_id = auth.uid()
    )
  );

-- RLS Policies for user_tokens
CREATE POLICY "Users can manage their own tokens" ON user_tokens
  FOR ALL USING (auth.uid() = user_id);

-- Create functions for common operations
CREATE OR REPLACE FUNCTION get_user_playlists(user_uuid UUID)
RETURNS TABLE (
  id UUID,
  title TEXT,
  description TEXT,
  created_at TIMESTAMPTZ,
  song_count BIGINT
) AS $$
BEGIN
  RETURN QUERY
  SELECT 
    ap.id,
    ap.title,
    ap.description,
    ap.created_at,
    COUNT(aps.song_id)::BIGINT as song_count
  FROM app_playlists ap
  LEFT JOIN app_playlist_songs aps ON ap.id = aps.app_playlist_id
  WHERE ap.user_id = user_uuid
  GROUP BY ap.id, ap.title, ap.description, ap.created_at
  ORDER BY ap.created_at DESC;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to get transfer statistics
CREATE OR REPLACE FUNCTION get_transfer_stats(user_uuid UUID)
RETURNS TABLE (
  total_transfers BIGINT,
  successful_transfers BIGINT,
  total_songs_processed BIGINT,
  total_songs_succeeded BIGINT
) AS $$
BEGIN
  RETURN QUERY
  SELECT 
    COUNT(*)::BIGINT as total_transfers,
    COUNT(CASE WHEN status = 'SUCCESS' THEN 1 END)::BIGINT as successful_transfers,
    SUM(total_songs_attempted)::BIGINT as total_songs_processed,
    SUM(songs_succeeded)::BIGINT as total_songs_succeeded
  FROM transfers
  WHERE user_id = user_uuid;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Success message
SELECT 'musicalil database setup completed successfully!' as status;
