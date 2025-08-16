
import { useState } from 'react'
export default function Transfer(){
  const [url, setUrl] = useState('')
  const [platform, setPlatform] = useState('spotify')
  const [status, setStatus] = useState(null)
  const [transferId, setTransferId] = useState(null)

  async function submit(e){
    e.preventDefault()
    setStatus('starting')
    const res = await fetch((process.env.NEXT_PUBLIC_BACKEND_URL || process.env.BACKEND_URL || 'http://localhost:8000') + '/api/v1/transfers/transfer', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ source_url: url, target_platform: platform })
    })
    const data = await res.json()
    setTransferId(data.transfer_id)
    setStatus('started')
    pollStatus(data.transfer_id)
  }

  async function pollStatus(id){
    setStatus('processing')
    const urlp = (process.env.NEXT_PUBLIC_BACKEND_URL || process.env.BACKEND_URL || 'http://localhost:8000') + '/api/v1/transfers/' + id
    let done = false
    while(!done){
      const r = await fetch(urlp)
      const json = await r.json()
      if(json.status && json.status !== 'PROCESSING' && json.status !== 'PENDING'){
        setStatus('completed')
        setStatus(json)
        done = true
        break
      }
      await new Promise(res => setTimeout(res, 800))
    }
  }

  return (
    <div className="min-h-screen bg-white p-8">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">Transfer a playlist</h1>
        <form onSubmit={submit} className="space-y-4">
          <input className="w-full p-2 border rounded" placeholder="Paste public playlist URL" value={url} onChange={e=>setUrl(e.target.value)} />
          <select className="p-2 border rounded" value={platform} onChange={e=>setPlatform(e.target.value)}>
            <option value="spotify">Spotify</option>
            <option value="apple">Apple Music</option>
            <option value="youtube">YouTube</option>
          </select>
          <button className="px-4 py-2 bg-pink-600 text-white rounded">Transfer</button>
        </form>
        <div className="mt-6">
        {status && typeof status === 'string' && <div>Status: {status}</div>}
        {status && typeof status === 'object' && (
          <div className="p-4 border rounded bg-gray-50">
            <div><strong>Status:</strong> {status.status}</div>
            <div><strong>Succeeded:</strong> {status.songs_succeeded}/{status.total_songs}</div>
            <details className="mt-2">
              <summary>Song results</summary>
              <ul className="mt-2">
                {status.songs.map((s,i)=>(
                  <li key={i} className="border-b py-2">
                    <div className="font-semibold">{s.title} — {s.artist}</div>
                    <div className="text-sm text-gray-600">Status: {s.status}{s.suggestion ? ' — suggestion available' : ''}</div>
                  </li>
                ))}
              </ul>
            </details>
          </div>
        )}
        </div>
      </div>
    </div>
  )
}
