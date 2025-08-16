
-- minimal schema for musicalil
create table if not exists platforms (
  id serial primary key,
  name text not null unique,
  display_name text not null
);

create table if not exists user_tokens (
  id uuid primary key default gen_random_uuid(),
  user_id uuid,
  platform text,
  access_token text,
  refresh_token text,
  scope text,
  expires_at timestamptz,
  created_at timestamptz default now()
);

create table if not exists songs (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  artist text not null,
  duration_ms int not null,
  isrc text,
  created_at timestamptz default now()
);

create table if not exists app_playlists (
  id uuid primary key default gen_random_uuid(),
  user_id uuid,
  title text not null,
  description text,
  created_at timestamptz default now()
);

create table if not exists transfers (
  id uuid primary key default gen_random_uuid(),
  user_id uuid,
  source_url text,
  target_platform text,
  status text default 'PENDING',
  total_songs int,
  songs_succeeded int default 0,
  songs_failed int default 0,
  created_at timestamptz default now()
);

create table if not exists transfer_song_details (
  id uuid primary key default gen_random_uuid(),
  transfer_id uuid,
  title text,
  artist text,
  duration_ms int,
  status text,
  suggestion jsonb,
  created_at timestamptz default now()
);
