import { useState } from 'react'
import { useNavigate } from 'react-router-dom'

import { Button } from '@/components/Common/Button'
import { useAuth } from '@/hooks/useAuth'

export function LoginForm() {
  const navigate = useNavigate()
  const { login, isLoading } = useAuth()

  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState<string | null>(null)

  return (
    <form
      className="space-y-3"
      onSubmit={async (e) => {
        e.preventDefault()
        setError(null)
        try {
          await login(email, password)
          navigate('/')
        } catch (err: any) {
          setError(err?.response?.data?.detail ?? 'Login failed')
        }
      }}
    >
      <div>
        <label className="text-xs text-slate-300">Email</label>
        <input
          className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          type="email"
          autoComplete="email"
          required
        />
      </div>
      <div>
        <label className="text-xs text-slate-300">Password</label>
        <input
          className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          type="password"
          autoComplete="current-password"
          required
        />
      </div>

      {error && <div className="text-sm text-red-400">{error}</div>}

      <Button type="submit" disabled={isLoading} className="w-full">
        Sign in
      </Button>
    </form>
  )
}
