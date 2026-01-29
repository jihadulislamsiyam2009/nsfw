export type AIProvider = 'openai' | 'gemini' | 'openrouter'

export type AIMessage = {
  id: string
  role: 'user' | 'assistant' | 'system'
  content: string
  createdAt: string
}

export type AIConfig = {
  provider: AIProvider
  isActive: boolean
}
