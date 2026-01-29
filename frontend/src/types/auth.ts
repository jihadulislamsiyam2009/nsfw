export type User = {
  id: string
  email: string
  created_at: string
}

export type AuthTokens = {
  access_token: string
  refresh_token: string
  token_type: 'bearer'
  expires_in: number
}
