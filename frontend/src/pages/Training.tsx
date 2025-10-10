import { useEffect, useState } from 'react'
import { api } from '../api/client'

export default function Training() {
  const [list, setList] = useState<any[]>([])
  const [name, setName] = useState('')

  const load = async () => {
    const res = await api.get('/training')
    setList(res.data)
  }

  useEffect(() => { load() }, [])

  const create = async () => {
    await api.post('/training', { name })
    setName('')
    setTimeout(load, 200)
  }

  return (
    <div style={{ padding: 24 }}>
      <h2>Training Jobs</h2>
      <div style={{ display: 'flex', gap: 8 }}>
        <input placeholder="job name" value={name} onChange={e => setName(e.target.value)} />
        <button onClick={create}>Create</button>
      </div>
      <ul>
        {list.map(j => (
          <li key={j.id}>{j.name} - {j.status}</li>
        ))}
      </ul>
    </div>
  )
}
