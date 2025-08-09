import React from 'react'
import { fetchProducts, Product } from '../services/api'
import ErrorBanner from '../components/ErrorBanner'

const platforms = ['coupang', 'naver', 'oliveyoung']

export default function IndexPage() {
  const [platform, setPlatform] = React.useState(platforms[0])
  const [category, setCategory] = React.useState('mask')
  const [loading, setLoading] = React.useState(false)
  const [products, setProducts] = React.useState<Product[]>([])
  const [error, setError] = React.useState<string | null>(null)

  const load = async () => {
    setLoading(true)
    setError(null)
    try {
      const data = await fetchProducts()
      setProducts(data)
    } catch (e: any) {
      setError(e?.message || 'Failed to fetch products')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ padding: 16 }}>
      <h1>MarketSnap</h1>
      <div style={{ display: 'flex', gap: 8, marginBottom: 12 }}>
        <select value={platform} onChange={(e) => setPlatform(e.target.value)}>
          {platforms.map(p => <option key={p} value={p}>{p}</option>)}
        </select>
        <input value={category} onChange={(e) => setCategory(e.target.value)} placeholder="category keyword" />
        <button onClick={load} disabled={loading}>{loading ? 'Loading…' : 'Load Products'}</button>
      </div>
      {error && <ErrorBanner message={error} />}
      <table style={{ width: '100%', borderCollapse: 'collapse' }}>
        <thead>
          <tr>
            <th align="left">Name</th>
            <th align="right">Price</th>
            <th align="right">Reviews</th>
          </tr>
        </thead>
        <tbody>
          {products.map((p) => (
            <tr key={p.id}>
              <td style={{ borderTop: '1px solid #eee', padding: 8 }}>{p.name}</td>
              <td style={{ borderTop: '1px solid #eee', padding: 8 }} align="right">{p.price.toLocaleString()}</td>
              <td style={{ borderTop: '1px solid #eee', padding: 8 }} align="right">{p.total_reviews}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}


