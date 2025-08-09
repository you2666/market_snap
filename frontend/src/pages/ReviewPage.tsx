import React from 'react'
import { analyzeReview } from '../services/api'
import ErrorBanner from '../components/ErrorBanner'

export default function ReviewPage() {
  const [text, setText] = React.useState('I love this product. Excellent quality and amazing value!')
  const [loading, setLoading] = React.useState(false)
  const [result, setResult] = React.useState<any>(null)
  const [error, setError] = React.useState<string | null>(null)

  const onAnalyze = async () => {
    setLoading(true)
    setError(null)
    try {
      const data = await analyzeReview(text)
      setResult(data)
    } catch (e: any) {
      setError(e?.message || 'Failed to analyze review')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ padding: 16 }}>
      <h1>Review Analysis</h1>
      <textarea value={text} onChange={(e) => setText(e.target.value)} rows={6} style={{ width: '100%' }} />
      <div style={{ marginTop: 8 }}>
        <button onClick={onAnalyze} disabled={loading || text.trim().length === 0}>
          {loading ? 'Analyzing…' : 'Analyze'}
        </button>
      </div>
      {error && <ErrorBanner message={error} />}
      {result && (
        <div style={{ marginTop: 12 }}>
          <div><strong>Sentiment:</strong> {result.sentiment.label} ({(result.sentiment.score * 100).toFixed(1)}%)</div>
          <div style={{ marginTop: 8 }}>
            <strong>Keywords:</strong>
            <div>{result.keywords.join(', ')}</div>
          </div>
          <div style={{ marginTop: 8 }}>
            <strong>Summary:</strong>
            <div>{result.summary}</div>
          </div>
        </div>
      )}
    </div>
  )
}


