
import Link from 'next/link'
export default function Home(){
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <header className="max-w-4xl mx-auto flex items-center justify-between">
        <h1 className="text-2xl font-bold">musicalil</h1>
        <nav className="space-x-4">
          <Link href="/transfer">Transfer</Link>
          <Link href="/account">Account</Link>
          <Link href="/history">History</Link>
        </nav>
      </header>
      <main className="max-w-4xl mx-auto mt-12">
        <h2 className="text-xl font-semibold">Cross-platform playlist transfer</h2>
        <p className="mt-4 text-gray-600">Link your streaming accounts and transfer playlists between Spotify, Apple Music and YouTube.</p>
        <div className="mt-8">
          <Link href="/transfer" className="px-4 py-2 bg-pink-600 text-white rounded">Try a transfer</Link>
        </div>
      </main>
    </div>
  )
}
