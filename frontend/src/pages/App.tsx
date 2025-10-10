import { Link } from 'react-router-dom'

export default function App() {
  return (
    <div style={{ padding: 24, fontFamily: 'sans-serif' }}>
      <h1>AI Dev Platform</h1>
      <nav style={{ display: 'flex', gap: 16 }}>
        <Link to="/datasets">Datasets</Link>
        <Link to="/training">Training</Link>
        <Link to="/models">Models</Link>
      </nav>
      <p>Welcome. Use the navigation to manage resources.</p>
    </div>
  )
}
