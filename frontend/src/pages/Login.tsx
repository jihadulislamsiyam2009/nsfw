import { useState } from 'react'

import { LoginForm } from '@/components/Auth/LoginForm'
import { RegisterForm } from '@/components/Auth/RegisterForm'

export function Login() {
  const [tab, setTab] = useState<'login' | 'register'>('login')

  return (
    <div className="flex h-full items-center justify-center p-4">
      <div className="w-full max-w-sm rounded border border-slate-800 bg-slate-900 p-4">
        <div className="mb-4 flex gap-2">
          <button
            className={`flex-1 rounded px-2 py-1 text-sm ${tab === 'login' ? 'bg-slate-800' : 'text-slate-400'}`}
            onClick={() => setTab('login')}
          >
            Login
          </button>
          <button
            className={`flex-1 rounded px-2 py-1 text-sm ${tab === 'register' ? 'bg-slate-800' : 'text-slate-400'}`}
            onClick={() => setTab('register')}
          >
            Register
          </button>
        </div>

        {tab === 'login' ? <LoginForm /> : <RegisterForm />}
      </div>
    </div>
  )
}
