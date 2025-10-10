import { useEffect, useState } from 'react'
import { api } from '../api/client'

export default function Datasets() {
  const [list, setList] = useState<any[]>([])
  const [name, setName] = useState('')
  const [file, setFile] = useState<File | null>(null)

  const load = async () => {
    const res = await api.get('/datasets')
    setList(res.data)
  }

  useEffect(() => {
    load()
  }, [])

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!file) return
    const form = new FormData()
    form.append('name', name)
    form.append('file', file)
    const res = await api.post('/datasets', form, { headers: { 'Content-Type': 'multipart/form-data' } })
    setName('')
    setFile(null)
    await load()
  }

  return (
    <div style={{ padding: 24 }}>
      <h2>Datasets</h2>
      <form onSubmit={onSubmit} style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
        <input placeholder="name" value={name} onChange={e => setName(e.target.value)} />
        <input type="file" onChange={e => setFile(e.target.files?.[0] || null)} />
        <button type="submit">Upload</button>
      </form>
      <ul>
        {list.map(d => (
          <li key={d.id}>{d.name} - {d.file_size} bytes</li>
        ))}
      </ul>
    </div>
  )
}
