export const API_URL = import.meta.env.VITE_API_URL as string | undefined
export const WS_URL = import.meta.env.VITE_WS_URL as string | undefined

export const STORAGE_KEYS = {
  accessToken: 'ide_access_token',
  refreshToken: 'ide_refresh_token',
} as const
