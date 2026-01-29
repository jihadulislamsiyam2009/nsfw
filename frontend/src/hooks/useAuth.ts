import { useAuthStore } from '@/store/authStore'

export function useAuth() {
  const { user, accessToken, isLoading, init, login, logout } = useAuthStore()
  return { user, accessToken, isLoading, init, login, logout, isAuthenticated: Boolean(user && accessToken) }
}
