import React, { useEffect } from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'

import { App } from './App'
import './App.css'

import { useAuthStore } from '@/store/authStore'

function Bootstrap() {
  const init = useAuthStore((s) => s.init)

  useEffect(() => {
    init().catch(() => {})
  }, [init])

  return (
    <BrowserRouter>
      <App />
    </BrowserRouter>
  )
}

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <Bootstrap />
  </React.StrictMode>,
)
