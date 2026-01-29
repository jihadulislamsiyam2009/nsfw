import { create } from 'zustand'

import * as filesApi from '@/services/files'
import type { FileItem } from '@/types'
import { debounce } from '@/utils/helpers'

type EditorState = {
  files: FileItem[]
  activeFileId: string | null
  openFileIds: string[]
  fileContentById: Record<string, string>
  dirtyFileIds: Record<string, boolean>
  isLoading: boolean
  loadFiles: (projectId: string) => Promise<void>
  openFile: (file: FileItem) => Promise<void>
  setActiveFile: (fileId: string) => void
  updateActiveFileContent: (content: string) => void
  saveFile: (fileId: string) => Promise<void>
  createFile: (projectId: string, path: string) => Promise<FileItem>
  deleteFile: (fileId: string) => Promise<void>
  refreshFileList: (projectId: string) => Promise<void>
}

export const useEditorStore = create<EditorState>((set, get) => {
  const debouncedSave = debounce(async (fileId: string) => {
    const content = get().fileContentById[fileId]
    await filesApi.updateFile(fileId, { content })
    set((s) => ({ dirtyFileIds: { ...s.dirtyFileIds, [fileId]: false } }))
  }, 750)

  return {
    files: [],
    activeFileId: null,
    openFileIds: [],
    fileContentById: {},
    dirtyFileIds: {},
    isLoading: false,
    loadFiles: async (projectId) => {
      set({ isLoading: true })
      try {
        const files = await filesApi.listFiles(projectId)
        set({ files })
      } finally {
        set({ isLoading: false })
      }
    },
    refreshFileList: async (projectId) => {
      const files = await filesApi.listFiles(projectId)
      set({ files })
    },
    openFile: async (file) => {
      const fileId = file.id
      if (!get().fileContentById[fileId]) {
        const full = await filesApi.getFile(fileId)
        set((s) => ({ fileContentById: { ...s.fileContentById, [fileId]: full.content ?? '' } }))
      }
      set((s) => ({
        activeFileId: fileId,
        openFileIds: s.openFileIds.includes(fileId) ? s.openFileIds : [...s.openFileIds, fileId],
      }))
    },
    setActiveFile: (fileId) => set({ activeFileId: fileId }),
    updateActiveFileContent: (content) => {
      const fileId = get().activeFileId
      if (!fileId) return
      set((s) => ({
        fileContentById: { ...s.fileContentById, [fileId]: content },
        dirtyFileIds: { ...s.dirtyFileIds, [fileId]: true },
      }))
      debouncedSave(fileId)
    },
    saveFile: async (fileId) => {
      const content = get().fileContentById[fileId] ?? ''
      await filesApi.updateFile(fileId, { content })
      set((s) => ({ dirtyFileIds: { ...s.dirtyFileIds, [fileId]: false } }))
    },
    createFile: async (projectId, path) => {
      const file = await filesApi.createFile(projectId, { path })
      set((s) => ({ files: [...s.files, file] }))
      return file
    },
    deleteFile: async (fileId) => {
      await filesApi.deleteFile(fileId)
      set((s) => ({
        files: s.files.filter((f) => f.id !== fileId),
        openFileIds: s.openFileIds.filter((id) => id !== fileId),
        activeFileId: s.activeFileId === fileId ? null : s.activeFileId,
      }))
    },
  }
})
