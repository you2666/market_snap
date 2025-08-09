import React from 'react'

export default function ErrorBanner({ message }: { message: string }) {
  if (!message) return null
  return (
    <div style={{ background: '#ffe6e6', color: '#990000', padding: 10, borderRadius: 6, margin: '8px 0' }}>
      {message}
    </div>
  )
}


