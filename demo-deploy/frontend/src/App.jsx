import { useEffect, useState } from 'react'

// Backend address. VITE_ vars are PUBLIC (they ship to the browser) — fine for a URL, never a secret.
const API = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export default function App() {
  const [items, setItems] = useState([])
  const [text, setText] = useState('')

  async function load() {
    const r = await fetch(`${API}/items`)
    setItems(await r.json())
  }
  useEffect(() => { load() }, [])

  async function save(e) {
    e.preventDefault()
    if (!text.trim()) return
    await fetch(`${API}/items`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    })
    setText('')
    load()
  }

  return (
    <main>
      <h1>Notes</h1>
      <p className="hint">Save one, refresh the page — it's still here.</p>
      <form onSubmit={save}>
        <input value={text} onChange={(e) => setText(e.target.value)} placeholder="type a note…" />
        <button>Save</button>
      </form>
      <ul>
        {items.map((it) => <li key={it.id}>{it.text}</li>)}
      </ul>
    </main>
  )
}
