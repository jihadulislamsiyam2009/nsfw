export type Project = {
  id: string
  user_id: string
  name: string
  description: string | null
  language: string
  created_at: string
  updated_at: string | null
}

export type FileItem = {
  id: string
  project_id: string
  path: string
  content?: string | null
  language: string
  created_at: string
  updated_at: string | null
}
