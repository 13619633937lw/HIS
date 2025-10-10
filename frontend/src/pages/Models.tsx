import { useEffect, useState } from 'react'
import { api } from '../api/client'

export default function Models() {
  const [list, setList] = useState<any[]>([])
  const [name, setName] = useState('')
  const [version, setVersion] = useState('v1')
  const [file, setFile] = useState<File | null>(null)

  const load = async () => {
    const res = await api.get('/models')
    setList(res.data)
  }

  useEffect(() => { load() }, [])

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!file) return
    const form = new FormData()
    form.append('name', name)
    form.append('version', version)
    form.append('file', file)
    await api.post('/models', form)
    setName('')
    setFile(null)
    await load()
  }

  return (
    <div style={{ padding: 24 }}>
      <h2>Model Registry</h2>
      <form onSubmit={onSubmit} style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
        <input placeholder="name" value={name} onChange={e => setName(e.target.value)} />
        <input placeholder="version" value={version} onChange={e => setVersion(e.target.value)} />
        <input type="file" onChange={e => setFile(e.target.files?.[0] || null)} />
        <button type="submit">Upload</button>
      </form>
      <ul>
        {list.map(m => (
          <li key={m.id}>{m.name}:{m.version} - {m.framework || 'n/a'}</li>
        ))}
      </ul>
    </div>
  )
}
