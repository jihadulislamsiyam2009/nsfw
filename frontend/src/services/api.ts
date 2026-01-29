import axios from 'axios'

import { API_URL, STORAGE_KEYS } from '@/utils/constants'

export const api = axios.create({
  baseURL: API_URL ?? 'http://localhost:8000/api',
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem(STORAGE_KEYS.accessToken)
  if (token) {
    config.headers = {
      ...(config.headers ?? {}),
      Authorization: `Bearer ${token}`,
    }
  }
  return config
})

api.interceptors.response.use(
  (res) => res,
  async (error) => {
    if (error?.response?.status !== 401) throw error
    throw error
  },
)
