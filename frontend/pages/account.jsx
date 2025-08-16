
import { useEffect, useState } from 'react'
export default function Account(){
  const [linked, setLinked] = useState({spotify:false,youtube:false,apple:false})

  useEffect(()=>{
    // In real app we'd fetch from backend whether the current user has tokens stored in Supabase
    // Here we just show mock state
  },[])

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">Account — Connected Services</h1>
        <div className="grid grid-cols-1 gap-4">
          <div className="p-4 border rounded flex items-center justify-between">
            <div><strong>Spotify</strong><div className="text-sm text-gray-600">Link your Spotify account to create playlists on your behalf.</div></div>
            <div>
              <a className="px-3 py-2 bg-green-600 text-white rounded" href={(process.env.NEXT_PUBLIC_BACKEND_URL||process.env.BACKEND_URL||'http://localhost:8000') + '/api/v1/oauth/spotify/login?redirect_uri=http://localhost:3000/account'}>Link</a>
            </div>
          </div>
          <div className="p-4 border rounded flex items-center justify-between">
            <div><strong>YouTube</strong><div className="text-sm text-gray-600">Link YouTube Music to create playlists.</div></div>
            <div>
              <a className="px-3 py-2 bg-green-600 text-white rounded" href="#">Link</a>
            </div>
          </div>
          <div className="p-4 border rounded flex items-center justify-between">
            <div><strong>Apple Music</strong><div className="text-sm text-gray-600">Link Apple Music via MusicKit (requires setup)</div></div>
            <div>
              <a className="px-3 py-2 bg-green-600 text-white rounded" href="#">Link</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
