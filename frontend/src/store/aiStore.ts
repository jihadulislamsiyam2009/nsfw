import { create } from 'zustand'

import type { AIMessage } from '@/types'
import { nowISO } from '@/utils/formatters'

type AIState = {
  messages: AIMessage[]
  isOpen: boolean
  toggle: () => void
  addMessage: (msg: Omit<AIMessage, 'id' | 'createdAt'>) => void
  clear: () => void
}

export const useAIStore = create<AIState>((set, get) => ({
  messages: [],
  isOpen: false,
  toggle: () => set({ isOpen: !get().isOpen }),
  addMessage: (msg) =>
    set((s) => ({
      messages: [
        ...s.messages,
        { id: crypto.randomUUID(), createdAt: nowISO(), ...msg },
      ],
    })),
  clear: () => set({ messages: [] }),
}))
