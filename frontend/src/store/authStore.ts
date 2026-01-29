import { create } from 'zustand'

import * as authApi from '@/services/auth'
import type { AuthTokens, User } from '@/types'
import { STORAGE_KEYS } from '@/utils/constants'

type AuthState = {
  user: User | null
  accessToken: string | null
  refreshToken: string | null
  isLoading: boolean
  init: () => Promise<void>
  login: (email: string, password: string) => Promise<void>
  logout: () => Promise<void>
}

function persistTokens(tokens: AuthTokens) {
  localStorage.setItem(STORAGE_KEYS.accessToken, tokens.access_token)
  localStorage.setItem(STORAGE_KEYS.refreshToken, tokens.refresh_token)
}

function clearTokens() {
  localStorage.removeItem(STORAGE_KEYS.accessToken)
  localStorage.removeItem(STORAGE_KEYS.refreshToken)
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  accessToken: localStorage.getItem(STORAGE_KEYS.accessToken),
  refreshToken: localStorage.getItem(STORAGE_KEYS.refreshToken),
  isLoading: false,
  init: async () => {
    const token = localStorage.getItem(STORAGE_KEYS.accessToken)
    if (!token) {
      set({ user: null, accessToken: null, refreshToken: null })
      return
    }

    set({ isLoading: true })
    try {
      const user = await authApi.me()
      set({ user, accessToken: token, refreshToken: localStorage.getItem(STORAGE_KEYS.refreshToken) })
    } catch {
      clearTokens()
      set({ user: null, accessToken: null, refreshToken: null })
    } finally {
      set({ isLoading: false })
    }
  },
  login: async (email, password) => {
    set({ isLoading: true })
    try {
      const tokens = await authApi.login(email, password)
      persistTokens(tokens)
      const user = await authApi.me()
      set({ user, accessToken: tokens.access_token, refreshToken: tokens.refresh_token })
    } finally {
      set({ isLoading: false })
    }
  },
  logout: async () => {
    const token = get().accessToken
    clearTokens()
    set({ user: null, accessToken: null, refreshToken: null })
    if (token) {
      try {
        await authApi.logout()
      } catch {
        // ignore
      }
    }
  },
}))
