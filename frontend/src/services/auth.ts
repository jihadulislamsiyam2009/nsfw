import { api } from './api'

import type { AuthTokens, User } from '@/types'

export async function register(email: string, password: string) {
  const res = await api.post<User>('/auth/register', { email, password })
  return res.data
}

export async function login(email: string, password: string) {
  const res = await api.post<AuthTokens>('/auth/login', { email, password })
  return res.data
}

export async function refresh(refreshToken: string) {
  const res = await api.post<AuthTokens>('/auth/refresh', { refresh_token: refreshToken })
  return res.data
}

export async function me() {
  const res = await api.get<User>('/auth/me')
  return res.data
}

export async function logout() {
  await api.post('/auth/logout')
}
