# musicalil Database Setup Guide

This guide will help you set up the complete database schema for the musicalil application.

## Prerequisites

1. **Supabase Account**: You'll need a Supabase project set up
2. **Database Access**: Access to the Supabase SQL Editor or PostgreSQL database

## Setup Options

### Option 1: Supabase (Recommended)

1. **Go to your Supabase Dashboard**

   - Navigate to your project
   - Click on "SQL Editor" in the left sidebar

2. **Run the Setup Script**

   - Copy the entire contents of `setup_database.sql`
   - Paste it into the SQL Editor
   - Click "Run" to execute the script

3. **Verify Setup**
   - Go to "Table Editor" in the left sidebar
   - You should see all the tables created:
     - `users`
     - `platforms`
     - `songs`
     - `external_playlists`
     - `app_playlists`
     - `app_playlist_songs`
     - `transfers`
     - `transfer_song_details`
     - `user_tokens`

### Option 2: Local PostgreSQL

1. **Install PostgreSQL** (if not already installed)
2. **Create a database** for musicalil
3. **Run the setup script**:
   ```bash
   psql -d your_database_name -f setup_database.sql
   ```

## Database Schema Overview

### Core Tables

1. **`users`** - Extends Supabase auth with additional user data
2. **`platforms`** - Defines supported music platforms (Spotify, Apple Music, YouTube)
3. **`songs`** - Canonical song information for cross-platform matching
4. **`external_playlists`** - Playlists from external platforms
5. **`app_playlists`** - Platform-agnostic playlists within musicalil
6. **`app_playlist_songs`** - Junction table linking songs to app playlists
7. **`transfers`** - Records of playlist transfer operations
8. **`transfer_song_details`** - Detailed results for each song in a transfer
9. **`user_tokens`** - OAuth tokens for platform authentication

### Key Features

- **Row Level Security (RLS)**: All user data is protected with Supabase RLS policies
- **Indexes**: Optimized for common queries (user playlists, transfers, etc.)
- **Foreign Keys**: Proper relationships between all tables
- **Helper Functions**: Built-in functions for common operations

## Environment Variables

After setting up the database, you'll need these environment variables in your `.env` file:

```env
# Supabase Configuration
SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key

# Frontend (Next.js)
NEXT_PUBLIC_SUPABASE_URL=your_supabase_project_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
```

## Testing the Setup

You can test that everything is working by running these queries in the SQL Editor:

```sql
-- Check if platforms were inserted
SELECT * FROM platforms;

-- Check if RLS is enabled
SELECT schemaname, tablename, rowsecurity
FROM pg_tables
WHERE schemaname = 'public'
AND tablename IN ('users', 'app_playlists', 'transfers');

-- Test the helper functions (will return empty results until you have data)
SELECT * FROM get_user_playlists('00000000-0000-0000-0000-000000000000');
SELECT * FROM get_transfer_stats('00000000-0000-0000-0000-000000000000');
```

## Troubleshooting

### Common Issues

1. **"relation auth.users does not exist"**

   - This is normal if you're not using Supabase
   - Remove the `REFERENCES auth.users(id)` constraint for local PostgreSQL

2. **"permission denied"**

   - Make sure you're using the service role key for admin operations
   - Check that RLS policies are correctly configured

3. **"duplicate key value violates unique constraint"**
   - The script uses `ON CONFLICT DO NOTHING` for platforms
   - This is expected behavior

### Getting Help

If you encounter issues:

1. Check the Supabase logs in the dashboard
2. Verify all environment variables are set correctly
3. Ensure your database user has the necessary permissions

## Next Steps

After setting up the database:

1. **Update your backend** to use the new schema
2. **Configure environment variables** in both frontend and backend
3. **Test the application** with the new database structure
4. **Set up API keys** for music platforms (Spotify, Apple Music, YouTube)

## Schema Changes

If you need to modify the schema later:

1. Create a new migration file in `supabase/migrations/`
2. Use `CREATE OR REPLACE` for functions
3. Use `ALTER TABLE` for table modifications
4. Test thoroughly before deploying to production
