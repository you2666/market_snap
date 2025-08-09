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
  try {
    const res = await axios.get(`${API_BASE}/api/products`)
    return res.data
  } catch (e: any) {
    const msg = e?.response?.data?.message || e?.message || 'Failed to fetch products'
    throw new Error(msg)
  }
}

export async function upsertProduct(product: Product): Promise<Product[]> {
  try {
    const res = await axios.post(`${API_BASE}/api/products`, product)
    return res.data
  } catch (e: any) {
    const msg = e?.response?.data?.message || e?.message || 'Failed to save product'
    throw new Error(msg)
  }
}

export async function analyzeReview(text: string): Promise<{ sentiment: { label: string, score: number }, keywords: string[], summary: string }> {
  try {
    const res = await axios.post(`${API_BASE}/api/analyze-review`, { text })
    return res.data
  } catch (e: any) {
    const msg = e?.response?.data?.message || e?.message || 'Failed to analyze review'
    throw new Error(msg)
  }
}


