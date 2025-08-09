import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export type Product = {
  id: string
  name: string
  price: number
  features: string[]
  total_reviews: number
}

export async function fetchProducts(): Promise<Product[]> {
  const res = await axios.get(`${API_BASE}/api/products`)
  return res.data
}

export async function upsertProduct(product: Product): Promise<Product[]> {
  const res = await axios.post(`${API_BASE}/api/products`, product)
  return res.data
}

export async function analyzeReview(text: string): Promise<{ sentiment: { label: string, score: number }, keywords: string[], summary: string }> {
  const res = await axios.post(`${API_BASE}/api/analyze-review`, { text })
  return res.data
}


