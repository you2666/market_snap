import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import IndexPage from './pages/IndexPage'
import ReviewPage from './pages/ReviewPage'

const App = () => (
  <BrowserRouter>
    <nav style={{ padding: 12, borderBottom: '1px solid #eee' }}>
      <Link to="/" style={{ marginRight: 12 }}>Home</Link>
      <Link to="/review">Analyze Review</Link>
    </nav>
    <Routes>
      <Route path="/" element={<IndexPage />} />
      <Route path="/review" element={<ReviewPage />} />
    </Routes>
  </BrowserRouter>
)

createRoot(document.getElementById('root')!).render(<App />)


