import { useState } from 'react'
import { useNavigate } from 'react-router-dom'

import { Button } from '@/components/Common/Button'
import * as authApi from '@/services/auth'
import { useAuth } from '@/hooks/useAuth'

export function RegisterForm() {
  const navigate = useNavigate()
  const { login, isLoading } = useAuth()

  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [confirm, setConfirm] = useState('')
  const [error, setError] = useState<string | null>(null)

  return (
    <form
      className="space-y-3"
      onSubmit={async (e) => {
        e.preventDefault()
        setError(null)

        if (password !== confirm) {
          setError('Passwords do not match')
          return
        }

        try {
          await authApi.register(email, password)
          await login(email, password)
          navigate('/')
        } catch (err: any) {
          setError(err?.response?.data?.detail ?? 'Registration failed')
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
          autoComplete="new-password"
          required
        />
      </div>
      <div>
        <label className="text-xs text-slate-300">Confirm password</label>
        <input
          className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
          value={confirm}
          onChange={(e) => setConfirm(e.target.value)}
          type="password"
          autoComplete="new-password"
          required
        />
      </div>

      {error && <div className="text-sm text-red-400">{error}</div>}

      <Button type="submit" disabled={isLoading} className="w-full">
        Create account
      </Button>
    </form>
  )
}
