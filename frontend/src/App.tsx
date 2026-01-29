import type { ReactNode } from 'react'
import { Navigate, Route, Routes } from 'react-router-dom'

import { MainLayout } from '@/components/Layout/MainLayout'
import { useAuth } from '@/hooks/useAuth'
import { Dashboard } from '@/pages/Dashboard'
import { Editor } from '@/pages/Editor'
import { Login } from '@/pages/Login'
import { NotFound } from '@/pages/NotFound'

function Protected({ children }: { children: ReactNode }) {
  const { isAuthenticated, isLoading } = useAuth()
  if (isLoading) return <div className="p-4 text-sm text-slate-400">Loading…</div>
  if (!isAuthenticated) return <Navigate to="/login" replace />
  return <>{children}</>
}

export function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />

      <Route
        path="/"
        element={
          <Protected>
            <MainLayout>
              <Dashboard />
            </MainLayout>
          </Protected>
        }
      />

      <Route
        path="/projects/:id"
        element={
          <Protected>
            <MainLayout>
              <Editor />
            </MainLayout>
          </Protected>
        }
      />

      <Route path="*" element={<NotFound />} />
    </Routes>
  )
}
